#!/usr/bin/env python3
"""为 video-redub Skill 提取本地视频的精确时长、逐秒关键帧和原音轨。

优先调用 ffmpeg / ffprobe；若环境未安装 ffmpeg 且当前为 macOS，
自动降级调用系统内置 swift + AVFoundation 完成拆帧与音频导出。
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def run_ffmpeg_pipeline(video: Path, out_dir: Path, interval: float | None) -> dict:
    probe_cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration:stream=codec_type,width,height,r_frame_rate",
        "-of", "json", str(video),
    ]
    probe = json.loads(subprocess.check_output(probe_cmd, text=True))
    duration = float(probe["format"]["duration"])
    v_stream = next((s for s in probe["streams"] if s.get("codec_type") == "video"), {})
    has_audio = any(s.get("codec_type") == "audio" for s in probe["streams"])

    step = interval if interval else (0.5 if duration <= 10.0 else (1.0 if duration <= 35.0 else 2.0))
    fps_expr = f"1/{step}"

    frame_pattern = str(out_dir / "frame_%02d.jpg")
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error", "-i", str(video),
            "-vf", f"fps={fps_expr},scale='min(960,iw)':-2",
            "-q:v", "4", frame_pattern,
        ],
        check=True,
    )

    audio_path = None
    if has_audio:
        audio_file = out_dir / "original_audio.m4a"
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-i", str(video), "-vn", "-c:a", "aac", "-b:a", "128k", str(audio_file)],
            check=True,
        )
        audio_path = str(audio_file)

    frames = sorted(str(p) for p in out_dir.glob("frame_*.jpg"))
    return {
        "backend": "ffmpeg",
        "video": str(video),
        "duration_sec": round(duration, 2),
        "width": v_stream.get("width"),
        "height": v_stream.get("height"),
        "has_audio": has_audio,
        "sample_interval_sec": step,
        "frames": frames,
        "audio_file": audio_path,
    }


SWIFT_EXTRACTOR = r'''
import Foundation
import AVFoundation
import CoreGraphics
import ImageIO
import UniformTypeIdentifiers

let args = CommandLine.arguments
let videoPath = args[1]
let outDir = args[2]
let customStep = Double(args[3]) ?? 0.0

try? FileManager.default.createDirectory(atPath: outDir, withIntermediateDirectories: true)
let url = URL(fileURLWithPath: videoPath)
let asset = AVURLAsset(url: url)
let duration = CMTimeGetSeconds(asset.duration)

var width = 0.0
var height = 0.0
var hasAudio = false
for track in asset.tracks {
    if track.mediaType == .video {
        width = Double(track.naturalSize.width)
        height = Double(track.naturalSize.height)
    } else if track.mediaType == .audio {
        hasAudio = true
    }
}

let step: Double = customStep > 0 ? customStep : (duration <= 10.0 ? 0.5 : (duration <= 35.0 ? 1.0 : 2.0))
let generator = AVAssetImageGenerator(asset: asset)
generator.appliesPreferredTrackTransform = true
generator.requestedTimeToleranceBefore = CMTime(seconds: 0.08, preferredTimescale: 600)
generator.requestedTimeToleranceAfter = CMTime(seconds: 0.08, preferredTimescale: 600)
generator.maximumSize = CGSize(width: 960, height: 960)

var frames: [String] = []
var t: Double = 0.0
var idx = 0
while t <= duration + 0.001 {
    let clamped = min(t, max(0.0, duration - 0.04))
    let time = CMTime(seconds: clamped, preferredTimescale: 600)
    if let cgImage = try? generator.copyCGImage(at: time, actualTime: nil) {
        let outFile = "\(outDir)/frame_\(String(format: "%02d", idx))_\(String(format: "%.1f", t))s.jpg"
        let outURL = URL(fileURLWithPath: outFile)
        if let dest = CGImageDestinationCreateWithURL(outURL as CFURL, UTType.jpeg.identifier as CFString, 1, nil) {
            CGImageDestinationAddImage(dest, cgImage, [kCGImageDestinationLossyCompressionQuality: 0.72] as CFDictionary)
            CGImageDestinationFinalize(dest)
            frames.append(outFile)
        }
    }
    t += step
    idx += 1
}

var audioOutPath: String? = nil
if hasAudio {
    let audioFile = "\(outDir)/original_audio.m4a"
    let audioURL = URL(fileURLWithPath: audioFile)
    try? FileManager.default.removeItem(at: audioURL)
    if let exporter = AVAssetExportSession(asset: asset, presetName: AVAssetExportPresetAppleM4A) {
        exporter.outputURL = audioURL
        exporter.outputFileType = .m4a
        let sem = DispatchSemaphore(value: 0)
        exporter.exportAsynchronously {
            if exporter.status == .completed {
                audioOutPath = audioFile
            }
            sem.signal()
        }
        sem.wait()
    }
}

let result: [String: Any] = [
    "backend": "macos-avfoundation",
    "video": videoPath,
    "duration_sec": (duration * 100).rounded() / 100,
    "width": Int(width),
    "height": Int(height),
    "has_audio": hasAudio,
    "sample_interval_sec": step,
    "frames": frames,
    "audio_file": audioOutPath as Any
]
if let data = try? JSONSerialization.data(withJSONObject: result, options: [.prettyPrinted]),
   let str = String(data: data, encoding: .utf8) {
    print(str)
}
'''


def run_macos_swift_pipeline(video: Path, out_dir: Path, interval: float | None) -> dict:
    with tempfile.NamedTemporaryFile("w", suffix=".swift", delete=False, encoding="utf-8") as tmp:
        tmp.write(SWIFT_EXTRACTOR)
        swift_file = tmp.name
    try:
        env = os.environ.copy()
        env.setdefault("TMPDIR", "/tmp")
        cmd = [
            "swift", "-module-cache-path", "/tmp/swift_mod_cache",
            swift_file, str(video), str(out_dir), str(interval or 0.0),
        ]
        output = subprocess.check_output(cmd, text=True, env=env, stderr=subprocess.DEVNULL)
        info = json.loads(output)
        if not info.get("frames"):
            info["warning"] = (
                "macOS AVFoundation 未能解码出视频帧（常见原因：当前处于受限沙箱环境导致 VideoToolbox 硬件解码被拦截 -12911，"
                "或视频编码不被原生 AVFoundation 支持）。建议安装 ffmpeg（brew install ffmpeg）或在非沙箱模式下重跑本脚本。"
            )
        return info
    finally:
        Path(swift_file).unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="提取视频精确时长、按秒关键帧与原音轨")
    parser.add_argument("video", help="本地视频文件路径")
    parser.add_argument("--out", default="/tmp/video_redub_ctx", help="输出目录（默认 /tmp/video_redub_ctx）")
    parser.add_argument("--interval", type=float, default=None, help="抽帧间隔秒数（默认自动按视频长度选择）")
    args = parser.parse_args()

    video = Path(args.video).expanduser().resolve()
    if not video.exists():
        print(json.dumps({"error": f"视频文件不存在: {video}"}, ensure_ascii=False))
        return 1

    out_dir = Path(args.out).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    if shutil.which("ffmpeg") and shutil.which("ffprobe"):
        info = run_ffmpeg_pipeline(video, out_dir, args.interval)
    elif platform.system() == "Darwin" and shutil.which("swift"):
        info = run_macos_swift_pipeline(video, out_dir, args.interval)
    else:
        print(json.dumps({"error": "未找到 ffmpeg/ffprobe，且非 macOS swift 环境。请先安装 ffmpeg。"}, ensure_ascii=False))
        return 2

    print(json.dumps(info, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
