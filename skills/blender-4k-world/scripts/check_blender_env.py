#!/usr/bin/env python3
"""
check_blender_env.py — Zero-dependency environment preflight check for `blender-4k-world`.

Detects:
  - Blender binary path and version (prefers 5.2+ LTS)
  - OS / architecture / CPU model & core counts
  - GPU(s) (Apple Silicon / Metal on macOS, NVIDIA via nvidia-smi on Linux/Windows)
  - Total & available RAM (flags Apple Silicon unified memory <= 24 GiB)
  - Disk space on target workspace (default safety margin >= 42 GiB)
  - FFmpeg / FFprobe availability for `finish.py` 0-frame-rerender muxing & QC

Outputs a structured JSON preflight report to stdout and exits 0 by default
(use --strict to exit 1 when critical blockers such as missing Blender or low disk occur).
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


DEFAULT_MIN_DISK_GIB = 42.0
RECOMMENDED_BLENDER_MINOR = (5, 2)


def run_cmd(cmd: List[str], timeout: float = 8.0) -> Tuple[int, str, str]:
    """Run a subprocess safely with stdin closed."""
    try:
        proc = subprocess.run(
            cmd,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=timeout,
            check=False,
        )
        return proc.returncode, proc.stdout.strip(), proc.stderr.strip()
    except (OSError, subprocess.SubprocessError) as exc:
        return -1, "", str(exc)


def find_blender_candidates(explicit: Optional[str]) -> List[Path]:
    candidates: List[Path] = []
    seen = set()

    def add(p: Optional[str]) -> None:
        if not p:
            return
        path = Path(p).expanduser()
        key = str(path)
        if key not in seen and path.is_file() and os.access(path, os.X_OK):
            seen.add(key)
            candidates.append(path)

    add(explicit)
    add(os.environ.get("BLENDER_BIN"))
    add(os.environ.get("BLENDER"))
    add(shutil.which("blender"))

    system = platform.system()
    if system == "Darwin":
        apps = Path("/Applications")
        if apps.is_dir():
            for app in sorted(apps.glob("Blender*.app"), reverse=True):
                add(str(app / "Contents/MacOS/Blender"))
        user_apps = Path.home() / "Applications"
        if user_apps.is_dir():
            for app in sorted(user_apps.glob("Blender*.app"), reverse=True):
                add(str(app / "Contents/MacOS/Blender"))
    elif system == "Linux":
        for p in ("/usr/bin/blender", "/usr/local/bin/blender", "/snap/bin/blender"):
            add(p)
    elif system == "Windows":
        pf = Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "Blender Foundation"
        if pf.is_dir():
            for exe in sorted(pf.glob("Blender*/blender.exe"), reverse=True):
                add(str(exe))

    return candidates


def parse_blender_version(output: str) -> Tuple[Optional[str], Optional[Tuple[int, int, int]]]:
    m = re.search(r"Blender\s+(\d+)\.(\d+)(?:\.(\d+))?", output)
    if not m:
        return None, None
    major = int(m.group(1))
    minor = int(m.group(2))
    patch = int(m.group(3) or 0)
    return f"{major}.{minor}.{patch}", (major, minor, patch)


def detect_blender(explicit: Optional[str]) -> Dict[str, Any]:
    candidates = find_blender_candidates(explicit)
    if not candidates:
        return {
            "found": False,
            "path": None,
            "version": None,
            "meets_5_2": False,
            "candidates": [],
        }

    chosen = candidates[0]
    rc, out, err = run_cmd([str(chosen), "--version"])
    raw = out or err
    ver_str, ver_tuple = parse_blender_version(raw)
    meets_5_2 = bool(ver_tuple and (ver_tuple[0], ver_tuple[1]) >= RECOMMENDED_BLENDER_MINOR)
    return {
        "found": rc == 0 and ver_str is not None,
        "path": str(chosen),
        "version": ver_str,
        "meets_5_2": meets_5_2,
        "candidates": [str(c) for c in candidates],
    }


def detect_cpu() -> Dict[str, Any]:
    system = platform.system()
    model = platform.processor() or platform.machine()
    physical_cores: Optional[int] = None
    logical_cores = os.cpu_count()

    if system == "Darwin":
        rc, out, _ = run_cmd(["sysctl", "-n", "machdep.cpu.brand_string"])
        if rc == 0 and out:
            model = out
        rc_p, out_p, _ = run_cmd(["sysctl", "-n", "hw.physicalcpu"])
        if rc_p == 0 and out_p.isdigit():
            physical_cores = int(out_p)
    elif system == "Linux":
        cpuinfo = Path("/proc/cpuinfo")
        if cpuinfo.is_file():
            text = cpuinfo.read_text(encoding="utf-8", errors="replace")
            m = re.search(r"^model name\s*:\s*(.+)$", text, re.MULTILINE)
            if m:
                model = m.group(1).strip()

    is_apple_silicon = system == "Darwin" and platform.machine().lower() in ("arm64", "aarch64")
    return {
        "model": model,
        "arch": platform.machine(),
        "logical_cores": logical_cores,
        "physical_cores": physical_cores,
        "is_apple_silicon": is_apple_silicon,
    }


def detect_memory() -> Dict[str, Any]:
    system = platform.system()
    total_bytes: Optional[int] = None
    avail_bytes: Optional[int] = None

    if system == "Darwin":
        rc, out, _ = run_cmd(["sysctl", "-n", "hw.memsize"])
        if rc == 0 and out.isdigit():
            total_bytes = int(out)
        rc_vm, vm_out, _ = run_cmd(["vm_stat"])
        if rc_vm == 0 and vm_out:
            page_m = re.search(r"page size of (\d+) bytes", vm_out)
            page_size = int(page_m.group(1)) if page_m else 16384
            pages = 0
            for label in ("Pages free", "Pages inactive", "Pages speculative", "Pages purgeable"):
                m = re.search(rf"{re.escape(label)}:\s+(\d+)\.", vm_out)
                if m:
                    pages += int(m.group(1))
            avail_bytes = pages * page_size
    elif system == "Linux":
        meminfo = Path("/proc/meminfo")
        if meminfo.is_file():
            text = meminfo.read_text(encoding="utf-8", errors="replace")
            m_tot = re.search(r"^MemTotal:\s+(\d+)\s+kB", text, re.MULTILINE)
            m_avail = re.search(r"^MemAvailable:\s+(\d+)\s+kB", text, re.MULTILINE)
            if m_tot:
                total_bytes = int(m_tot.group(1)) * 1024
            if m_avail:
                avail_bytes = int(m_avail.group(1)) * 1024

    def to_gib(val: Optional[int]) -> Optional[float]:
        return round(val / (1024 ** 3), 2) if val is not None else None

    return {
        "total_gib": to_gib(total_bytes),
        "available_gib": to_gib(avail_bytes),
        "unified_memory": system == "Darwin" and platform.machine().lower() in ("arm64", "aarch64"),
    }


def detect_gpus() -> Dict[str, Any]:
    system = platform.system()
    gpus: List[Dict[str, Any]] = []
    backend = "CPU"
    t4_detected = False

    # 1. Check NVIDIA GPU via nvidia-smi (Linux / Windows / Colab)
    nvidia_smi = shutil.which("nvidia-smi")
    if nvidia_smi:
        rc, out, _ = run_cmd(
            [
                nvidia_smi,
                "--query-gpu=name,memory.total,driver_version",
                "--format=csv,noheader,nounits",
            ]
        )
        if rc == 0 and out:
            for line in out.splitlines():
                parts = [p.strip() for p in line.split(",")]
                if len(parts) >= 2:
                    name = parts[0]
                    vram_mib = int(parts[1]) if parts[1].isdigit() else None
                    driver = parts[2] if len(parts) >= 3 else None
                    gpus.append(
                        {
                            "vendor": "NVIDIA",
                            "name": name,
                            "vram_gib": round(vram_mib / 1024.0, 2) if vram_mib else None,
                            "driver": driver,
                        }
                    )
                    if "T4" in name.upper():
                        t4_detected = True
            if gpus:
                backend = "OPTIX"

    # 2. macOS GPU detection via system_profiler
    if system == "Darwin" and not gpus:
        rc, out, _ = run_cmd(["system_profiler", "SPDisplaysDataType", "-json"], timeout=10.0)
        if rc == 0 and out:
            try:
                data = json.loads(out)
                for item in data.get("SPDisplaysDataType", []):
                    name = item.get("sppci_model") or item.get("_name") or "Apple GPU"
                    cores = item.get("sppci_cores")
                    metal = item.get("spdisplays_mtlgpufamilysupport") or item.get("spdisplays_metal")
                    gpus.append(
                        {
                            "vendor": "Apple" if "Apple" in str(name) else "macOS",
                            "name": str(name),
                            "cores": int(cores) if str(cores).isdigit() else cores,
                            "metal": str(metal) if metal else None,
                        }
                    )
                if gpus:
                    backend = "METAL"
            except json.JSONDecodeError:
                pass

    return {
        "recommended_cycles_backend": backend,
        "devices": gpus,
        "colab_t4_warning": t4_detected,
    }


def detect_disk(target_dir: Path, min_disk_gib: float) -> Dict[str, Any]:
    resolved = target_dir.expanduser().resolve()
    probe = resolved if resolved.exists() else resolved.parent
    usage = shutil.disk_usage(probe)
    total_gib = round(usage.total / (1024 ** 3), 2)
    free_gib = round(usage.free / (1024 ** 3), 2)
    used_gib = round(usage.used / (1024 ** 3), 2)
    return {
        "target_dir": str(resolved),
        "total_gib": total_gib,
        "used_gib": used_gib,
        "free_gib": free_gib,
        "min_required_gib": min_disk_gib,
        "meets_margin": free_gib >= min_disk_gib,
    }


def detect_media_tools() -> Dict[str, Any]:
    tools: Dict[str, Any] = {}
    for name in ("ffmpeg", "ffprobe"):
        path = shutil.which(name)
        version = None
        if path:
            rc, out, _ = run_cmd([path, "-version"])
            if rc == 0 and out:
                first_line = out.splitlines()[0]
                m = re.search(r"version\s+([^\s]+)", first_line)
                version = m.group(1) if m else first_line[:40]
        tools[name] = {"found": bool(path), "path": path, "version": version}
    return tools


def build_recommendations(
    blender: Dict[str, Any],
    cpu: Dict[str, Any],
    memory: Dict[str, Any],
    gpu: Dict[str, Any],
    disk: Dict[str, Any],
    media: Dict[str, Any],
) -> Tuple[List[str], Dict[str, Any]]:
    warnings: List[str] = []

    if not blender["found"]:
        warnings.append("Blender executable not found. Install Blender 5.2+ LTS or pass --blender /path/to/Blender.")
    elif not blender["meets_5_2"]:
        warnings.append(f"Blender {blender['version']} detected; Blender 5.2+ LTS is recommended for full compatibility.")

    if not disk["meets_margin"]:
        warnings.append(
            f"Free disk space ({disk['free_gib']} GiB) is below the {disk['min_required_gib']} GiB safety margin."
        )

    if gpu["colab_t4_warning"]:
        warnings.append(
            "NVIDIA Tesla T4 detected. Benchmark 2 identical 4K frames against local hardware before rendering; release if slower."
        )

    if not media["ffmpeg"]["found"] or not media["ffprobe"]["found"]:
        warnings.append("FFmpeg/FFprobe missing; required for finish.py 0-frame-rerender muxing and frame QC.")

    backend = gpu["recommended_cycles_backend"]
    total_ram = memory.get("total_gib") or 0.0
    if cpu["is_apple_silicon"]:
        denoiser = "CPU_OIDN"
        tile_px = 768 if total_ram <= 24.5 else 1024
        note = "Apple Silicon unified memory: use Metal raytracing + CPU OIDN to avoid swap spikes."
    elif backend == "OPTIX":
        denoiser = "BENCHMARK_OPTIX_VS_CPU_OIDN"
        tile_px = 768
        note = "NVIDIA GPU: use OptiX raytracing and benchmark 2-frame speed before committing full segments."
    else:
        denoiser = "CPU_OIDN"
        tile_px = 512
        note = "CPU fallback detected: limit this node to Workbench/clay checks or low-res previews."

    preset = {
        "cycles_device": backend,
        "denoiser": denoiser,
        "tile_size_px": tile_px,
        "shutter_frames": 0.35,
        "png_compression": 45,
        "suggested_4k_samples": "11-16",
        "rationale": note,
    }
    return warnings, preset


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Preflight hardware & Blender environment audit for blender-4k-world."
    )
    parser.add_argument("--blender", default=None, help="Explicit path to Blender binary")
    parser.add_argument(
        "--target-dir",
        default=".",
        help="Directory to check free disk margin (default: current working directory)",
    )
    parser.add_argument(
        "--min-disk-gib",
        type=float,
        default=DEFAULT_MIN_DISK_GIB,
        help=f"Minimum free disk space in GiB (default: {DEFAULT_MIN_DISK_GIB})",
    )
    parser.add_argument("--compact", action="store_true", help="Print single-line JSON output")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit with code 1 if Blender is missing or disk margin check fails",
    )
    args = parser.parse_args(argv)

    blender = detect_blender(args.blender)
    cpu = detect_cpu()
    memory = detect_memory()
    gpu = detect_gpus()
    disk = detect_disk(Path(args.target_dir), args.min_disk_gib)
    media = detect_media_tools()
    warnings, preset = build_recommendations(blender, cpu, memory, gpu, disk, media)

    ok_core = blender["found"] and disk["meets_margin"]
    report = {
        "status": "ok" if (ok_core and not warnings) else ("warn" if ok_core else "blocked"),
        "platform": {
            "system": platform.system(),
            "release": platform.release(),
            "python": platform.python_version(),
        },
        "blender": blender,
        "cpu": cpu,
        "memory": memory,
        "gpu": gpu,
        "disk": disk,
        "media_tools": media,
        "recommended_preset": preset,
        "warnings": warnings,
    }

    if args.compact:
        print(json.dumps(report, ensure_ascii=False))
    else:
        print(json.dumps(report, ensure_ascii=False, indent=2))

    if args.strict and not ok_core:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
