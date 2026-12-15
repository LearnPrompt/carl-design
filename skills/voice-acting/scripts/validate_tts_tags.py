#!/usr/bin/env python3
"""校验 Seed TTS 3.0 带标签台词的语法、白名单、互斥冲突、密度与预估朗读时长。"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

EMOTION_TAGS = {
    "happy", "excited", "confident", "reassuring", "curious", "surprised",
    "thoughtful", "serious", "calm", "sad", "disappointed", "hopeless",
    "distressed", "desperate", "pleading", "sympathetic", "guilty",
    "embarrassed", "nervous", "worried", "fearful", "panicked", "angry",
    "frustrated", "disgusted", "sarcastic", "bored", "indifferent",
    "laughing", "crying", "casual",
}

DELIVERY_TAGS = {
    "very low pitch", "low pitch", "high pitch", "very high pitch",
    "very slow", "slow", "fast", "very fast",
    "very quiet", "quiet", "loud", "very loud",
    "hurried", "stammering", "whispering", "soft", "shouting",
    "muttering", "weak", "tired", "in pain", "panting", "trembling",
    "muffled", "slightly hurried",
}

VOCAL_TAGS = {
    "laughs", "chuckles", "giggles", "laughing hysterically",
    "sighs", "inhales", "inhales deeply", "gasps", "exhales", "exhales sharply",
    "pants", "wheezing", "coughs", "clears throat", "swallows",
    "sniffs", "snorts", "sneezes", "yawns", "smacks lips", "clicks tongue",
    "gargles", "grunts", "groans", "scoffs", "whimpers", "cries", "sobs",
    "wails", "screams",
}

ALL_VALID_TAGS = EMOTION_TAGS | DELIVERY_TAGS | VOCAL_TAGS

CONFLICT_GROUPS = [
    ({"whispering", "quiet", "very quiet"}, {"shouting", "loud", "very loud"}),
    ({"very slow", "slow"}, {"fast", "very fast", "hurried"}),
    ({"very low pitch", "low pitch"}, {"high pitch", "very high pitch"}),
    ({"happy", "excited"}, {"sad", "hopeless", "crying", "angry"}),
]


def validate(text: str) -> dict:
    errors: list[str] = []
    warnings: list[str] = []

    # 检查全角中括号误用
    if "【" in text or "】" in text or "［" in text or "］" in text:
        errors.append("检测到全角方括号（【】或［］），Seed TTS 3.0 必须使用半角英文方括号 [...]")

    # 匹配所有 [...] 标签
    tag_matches = list(re.finditer(r"\[([^\[\]]+)\]", text))
    tags_found = [m.group(1) for m in tag_matches]

    for raw in tags_found:
        if re.search(r"[\u4e00-\u9fff]", raw):
            errors.append(f"标签 [{raw}] 包含中文，模型会直接朗读出来，必须改用官方英文原名")
            continue
        cleaned = raw.strip()
        if cleaned != raw:
            warnings.append(f"标签 [{raw}] 首尾有多余空格，建议写成 [{cleaned}]")
        if cleaned.lower() != cleaned:
            warnings.append(f"标签 [{raw}] 含大写字母，建议统一小写 [{cleaned.lower()}]")
        if cleaned.lower() not in ALL_VALID_TAGS:
            errors.append(f"未知标签 [{cleaned}]：不在 Seed TTS 3.0 官方 82+ 标签白名单内")

    # 检查连续叠加标签（>=3 个或互斥冲突）
    for run in re.finditer(r"(?:\[[^\[\]]+\]\s*){2,}", text):
        combo = [m.group(1).strip().lower() for m in re.finditer(r"\[([^\[\]]+)\]", run.group())]
        if len(combo) > 2:
            warnings.append(f"同一位置连续叠加了 {len(combo)} 个标签 {combo}，建议最多叠加 2 个互补标签")
        combo_set = set(combo)
        for group_a, group_b in CONFLICT_GROUPS:
            if (combo_set & group_a) and (combo_set & group_b):
                errors.append(f"检测到互斥标签叠加：{combo}，请拆分到不同分句或删去冲突项")

    # 剥离标签计算纯台词字数与时长
    plain = re.sub(r"\[[^\[\]]+\]", "", text)
    han_chars = len(re.findall(r"[\u4e00-\u9fff]", plain))
    en_words = len(re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", plain))
    vocal_count = sum(1 for t in tags_found if t.strip().lower() in VOCAL_TAGS)

    # 估算时长（中文约 3.8 字/秒，英文约 2.6 词/秒，每个点状副语言约 0.5 秒）
    est_sec = round(han_chars / 3.8 + en_words / 2.6 + vocal_count * 0.5, 1)

    # 按连续标签簇统计打断频次（双标签组合如 [soft][happy] 算 1 处转折点）
    cluster_count = len(list(re.finditer(r"(?:\[[^\[\]]+\]\s*)+", text)))
    if han_chars > 25 and cluster_count > 0:
        chars_per_cluster = han_chars / cluster_count
        if chars_per_cluster < 7:
            warnings.append(f"情绪切换偏密（平均每 {chars_per_cluster:.1f} 个汉字切换 1 次），实测过密容易显刻意")

    return {
        "ok": len(errors) == 0,
        "tag_count": len(tags_found),
        "tags": tags_found,
        "han_chars": han_chars,
        "en_words": en_words,
        "estimated_duration_sec": est_sec,
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="校验 Seed TTS 3.0 行内控制标签语法与密度")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--text", help="待校验的 Seed TTS 3.0 文本")
    group.add_argument("--file", help="待校验的文本文件路径")
    args = parser.parse_args()

    text = args.text if args.text is not None else Path(args.file).read_text(encoding="utf-8")
    result = validate(text)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
