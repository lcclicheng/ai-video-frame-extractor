#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ai-video-frame-extractor — batch extract the FIRST and LAST frame of AI videos.

Author : Ernest Li (@rillvela)
Links  : https://rillvela.booth.pm/ | https://rillvela.gumroad.com/ | https://x.com/rillvela
License: MIT

Why / なぜ:
  In Image-to-Video (I2V) production, the cleanest way to keep a character
  continuous across cuts is to feed the LAST frame of clip N as the START
  image of clip N+1. Doing that by hand, frame by frame, is slow and error-prone.
  I2V動画のカット間でキャラクターの連続性を保つには、前カットの最終フレームを
  次カットの開始画像として使うのが最も確実です。本ツールはその書き出しを一括化します。

Requirements / 必要環境:
  - Python 3.8+ (standard library only — zero pip installs / 追加pip不要)
  - ffmpeg on PATH  (Windows: winget install Gyan.FFmpeg)

Outputs / 出力:
  <video>_first.png|jpg and <video>_last.png|jpg into <folder>/extracted_frames
  (or the folder given with -o/--output).
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path
from typing import List, Optional, Tuple

__version__ = "1.0.0"

VIDEO_EXTENSIONS = {".mp4", ".mov", ".webm", ".mkv", ".avi", ".m4v"}
BOOTH_URL = "https://rillvela.booth.pm/"
GUMROAD_URL = "https://rillvela.gumroad.com/"


def check_ffmpeg() -> Tuple[bool, str]:
    """Return (available, version line) for ffmpeg on PATH."""
    ffmpeg_path = shutil.which("ffmpeg")
    if not ffmpeg_path:
        return False, ""
    try:
        res = subprocess.run(
            [ffmpeg_path, "-version"], capture_output=True, text=True, timeout=10
        )
        first_line = res.stdout.splitlines()[0] if res.stdout else ffmpeg_path
        return res.returncode == 0, first_line
    except Exception:
        return False, ""


def print_ffmpeg_help() -> None:
    print("=" * 60)
    print("[ERROR] ffmpeg was not found on PATH. / ffmpeg が見つかりません。")
    print("-" * 60)
    print("This tool uses ffmpeg to decode video frames.")
    print("Install ffmpeg, then restart your terminal and try again:")
    print("  Windows : winget install Gyan.FFmpeg")
    print("  macOS   : brew install ffmpeg")
    print("  Ubuntu  : sudo apt install ffmpeg")
    print("=" * 60)


def _run(cmd: List[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True)


def create_demo_video(demo_dir: Path) -> Path:
    """Generate a tiny 2-second synthetic test clip with ffmpeg's testsrc2."""
    demo_dir.mkdir(parents=True, exist_ok=True)
    sample = demo_dir / "sample_cut01.mp4"
    res = _run([
        "ffmpeg", "-y", "-v", "error",
        "-f", "lavfi", "-i", "testsrc2=size=640x360:rate=24:duration=2",
        "-c:v", "libx264", "-pix_fmt", "yuv420p",
        str(sample),
    ])
    if res.returncode != 0 or not sample.exists():
        print(f"[ERROR] Could not create demo video: {res.stderr.strip()[-300:]}")
        sys.exit(1)
    return sample


def extract_frames_for_video(
    video_path: Path, out_dir: Path, img_format: str = "png"
) -> Tuple[bool, str]:
    """Write <stem>_first and <stem>_last images for one video."""
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = video_path.stem
    first_out = out_dir / f"{stem}_first.{img_format}"
    last_out = out_dir / f"{stem}_last.{img_format}"
    quality = ["-q:v", "2"] if img_format == "jpg" else []

    # 1) First frame
    res1 = _run([
        "ffmpeg", "-y", "-v", "error",
        "-i", str(video_path),
        "-vf", "select=eq(n\\,0)",
        "-vframes", "1", *quality,
        str(first_out),
    ])
    if res1.returncode != 0 or not first_out.exists():
        return False, f"first frame failed: {res1.stderr.strip()[-200:]}"

    # 2) Last frame: seek to 0.1 s before the end and keep updating one image,
    #    so the final decoded frame is the one left on disk.
    res2 = _run([
        "ffmpeg", "-y", "-v", "error",
        "-sseof", "-0.1",
        "-i", str(video_path),
        "-update", "1", "-q:v", "2",
        str(last_out),
    ])
    if res2.returncode != 0 or not last_out.exists():
        # Fallback for very short clips: reverse the stream and take frame 0.
        res2 = _run([
            "ffmpeg", "-y", "-v", "error",
            "-i", str(video_path),
            "-vf", "reverse",
            "-vframes", "1", *quality,
            str(last_out),
        ])
        if res2.returncode != 0 or not last_out.exists():
            return False, f"last frame failed: {res2.stderr.strip()[-200:]}"

    return True, f"{first_out.name}, {last_out.name}"


def collect_videos(input_path: Path, recursive: bool) -> List[Path]:
    if input_path.is_file():
        return [input_path] if input_path.suffix.lower() in VIDEO_EXTENSIONS else []
    pattern = "**/*" if recursive else "*"
    return sorted(
        p for p in input_path.glob(pattern)
        if p.is_file() and p.suffix.lower() in VIDEO_EXTENSIONS
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="extract_first_last_frame.py",
        description=(
            "Batch-extract the first & last frame of AI video clips "
            "(I2V continuity helper). / AI動画の先頭・最終フレーム一括抽出"
        ),
        epilog=(
            "Examples:  python extract_first_last_frame.py --demo   |   "
            "python extract_first_last_frame.py ./ep01 --format jpg -r"
        ),
    )
    parser.add_argument("input", nargs="?", help="video file or folder")
    parser.add_argument("-o", "--output", help="output folder (default: <folder>/extracted_frames)")
    parser.add_argument("--format", choices=["png", "jpg"], default="png",
                        help="image format (default: png)")
    parser.add_argument("-r", "--recursive", action="store_true",
                        help="also scan sub-folders")
    parser.add_argument("--check", action="store_true",
                        help="only check Python and ffmpeg availability")
    parser.add_argument("--demo", action="store_true",
                        help="generate a sample clip and run an extraction test")
    parser.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)

    print("=" * 60)
    print(f" AI Video First/Last Frame Extractor v{__version__}  (@rillvela)")
    print(f" Pro toolbox: {BOOTH_URL}  |  English kits: {GUMROAD_URL}")
    print("=" * 60)

    ok, ver = check_ffmpeg()
    if args.check:
        print(f"Python : {sys.version.split()[0]} (OK)")
        if ok:
            print(f"ffmpeg : {ver} (OK)")
            print("\n[RESULT] Environment OK — ready to extract. / 動作環境は正常です。")
            return 0
        print("ffmpeg : NOT FOUND (NG)")
        print_ffmpeg_help()
        return 1

    if not ok:
        print_ffmpeg_help()
        return 1

    if args.demo:
        demo_root = Path(args.output) if args.output else Path.cwd() / "demo_frame_extractor"
        sample = create_demo_video(demo_root / "input_videos")
        out_dir = demo_root / "extracted_frames"
        print(f"[DEMO] Created sample video: {sample}")
        success, msg = extract_frames_for_video(sample, out_dir, args.format)
        if success:
            print(f"[DONE] Extraction succeeded: {msg}")
            print(f"[OUT ] {out_dir}")
            return 0
        print(f"[FAIL] {msg}")
        return 1

    if not args.input:
        build_parser().print_help()
        return 1

    input_path = Path(args.input).expanduser().resolve()
    if not input_path.exists():
        print(f"[ERROR] Path does not exist: {input_path}")
        return 1

    videos = collect_videos(input_path, args.recursive)
    if not videos:
        print(f"[INFO] No video files (MP4/MOV/WEBM/MKV/AVI) found in: {input_path}")
        return 0

    default_out = (input_path.parent if input_path.is_file() else input_path) / "extracted_frames"
    out_dir = Path(args.output).expanduser().resolve() if args.output else default_out

    print(f"[IN  ] {len(videos)} video file(s)")
    print(f"[OUT ] {out_dir}\n")

    ok_count = ng_count = 0
    for idx, vp in enumerate(videos, 1):
        success, msg = extract_frames_for_video(vp, out_dir, args.format)
        status = "OK" if success else "NG"
        ok_count += success
        ng_count += not success
        print(f"  [{idx}/{len(videos)}] {status} : {vp.name} -> {msg}")

    print("\n" + "-" * 60)
    print(f"Finished: {ok_count} succeeded / {ng_count} failed")
    print("Need clip audit CSVs + HTML contact sheets for client review?")
    print(f"  Pro Windows Toolbox (JP): {BOOTH_URL}")
    print(f"  English production kits : {GUMROAD_URL}")
    print("-" * 60)
    return 0 if ng_count == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
