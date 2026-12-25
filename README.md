# AI Video First/Last Frame Extractor

**Batch-extract the first and last frame of every AI video clip — one command, zero pip installs.**
Windows drag-and-drop · MP4 / MOV / WEBM / MKV / AVI · PNG or JPG output · Python 3.8+ standard library only.

> 🇯🇵 **日本語の概要は[下部](#日本語)にあります。**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue)
![Dependencies: none](https://img.shields.io/badge/pip%20installs-0-brightgreen)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)

---

## The problem

Image-to-Video (I2V) models — and AI manga-drama (漫剧 / 漫画動画) pipelines built on them — rarely keep a character continuous across cuts. The most reliable fix is structural:

> **Use the LAST frame of clip _N_ as the START image of clip _N+1_.**

Doing that by hand means opening every clip in a player, scrubbing to the end, screenshotting, cropping player UI… for hundreds of clips per episode.

## The solution

Drop a folder of clips in, get every `_first` and `_last` frame out, named after its source clip and ready to re-upload as the next I2V start image.

```
ep01/
├── cut01.mp4
├── cut02.mp4
└── extracted_frames/
    ├── cut01_first.png
    ├── cut01_last.png   ← start image for cut02
    ├── cut02_first.png
    └── cut02_last.png   ← start image for cut03
```

## Quick start

```bash
# 1. Check your environment (Python + ffmpeg)
python extract_first_last_frame.py --check

# 2. Self-test: generates a 2-second sample clip and extracts its frames
python extract_first_last_frame.py --demo

# 3. Process a whole folder (PNG by default)
python extract_first_last_frame.py ./ep01

# 4. JPG output, including sub-folders, custom output folder
python extract_first_last_frame.py ./season1 --format jpg -r -o ./season1_frames
```

**Windows:** drag a video file or folder onto `run_extract_frames.bat`, or double-click it for a menu (extract PNG / extract JPG / environment check / demo).

### Requirements

| | |
|---|---|
| Python | 3.8 or newer — **no pip packages needed** |
| ffmpeg | must be on `PATH` — Windows: `winget install Gyan.FFmpeg` · macOS: `brew install ffmpeg` · Ubuntu: `sudo apt install ffmpeg` |
| OS | Windows 10/11, macOS, Linux |

### Options

| Option | Description |
|---|---|
| `input` | A video file or a folder of videos |
| `-o, --output` | Output folder (default: `<folder>/extracted_frames`) |
| `--format {png,jpg}` | Output image format (default: `png`) |
| `-r, --recursive` | Also scan sub-folders |
| `--check` | Only verify Python and ffmpeg |
| `--demo` | Generate a sample clip and run an extraction test |
| `-V, --version` | Show version |

Exit code is `0` when every clip succeeds, `1` otherwise (handy in batch scripts).

## Free tool vs. Pro Toolbox

| Feature | **This repo (Free, MIT)** | **Windows Automation Toolbox Pro** |
|---|:---:|:---:|
| First & last frame batch extraction | ✅ | ✅ |
| PNG / JPG, recursive folders | ✅ | ✅ |
| Windows drag-and-drop `.bat` | ✅ | ✅ (interactive JP menu) |
| Clip audit: resolution, FPS, duration, codec, 0-byte files, naming rules | — | ✅ |
| Excel-ready audit CSV (UTF-8 BOM, no mojibake on Windows) | — | ✅ |
| Standalone HTML contact sheet with 4D QC checkboxes for client review | — | ✅ |
| Demo dataset generator (incl. faulty files) | sample clip only | ✅ |
| PDF manual | README | ✅ 2-page manual |

The Pro Toolbox is part of the Japanese lineup on **[BOOTH → ernestli.booth.pm](https://ernestli.booth.pm/)**. English production kits (QC checklist, Excel production kit, Action State Chain kit, Windows asset batch QC tool, complete bundle) are on **[Gumroad → licorice620.gumroad.com](https://licorice620.gumroad.com/)**.

## About the author

Built by **Ernest Li ([@rillvela](https://x.com/rillvela))** — AI video pipeline builder and QC lead behind 5 commercial AI manga-dramas (884 storyboard clips, 3,005 managed assets) and a 1,000+ clips/day AI video QC workflow.

- 🛒 BOOTH (日本語): https://ernestli.booth.pm/
- 🛒 Gumroad (English): https://licorice620.gumroad.com/
- 𝕏 X / Twitter: https://x.com/rillvela
- 💼 Portfolio: https://portfolio.ernestbuilds.top/
-  All stores: https://lcclicheng.github.io/rillvela-shop/
-   Ko-fi: https://ko-fi.com/ernestli/shop
-    Payhip: https://payhip.com/ernestLi
-     itch.io: https://lcclicheng.itch.io/

## License

[MIT](LICENSE) © 2026 Ernest Li / @rillvela

---

<a id="日本語"></a>
## 日本語

**AI動画の先頭・最終フレームを一括抽出する無料ツールです。**

I2V（Image-to-Video）で「前のカットの最終フレームを、次のカットの開始画像に使う」ことで、カット間のキャラクター連続性を保ちやすくなります。本ツールはフォルダ内の MP4 / MOV / WEBM などから、先頭フレーム（`_first`）と最終フレーム（`_last`）を一括で PNG / JPG 出力します。

- Python 3.8 以上（標準ライブラリのみ・追加 pip 不要）、ffmpeg が必要（`winget install Gyan.FFmpeg`）
- Windows は `run_extract_frames.bat` に動画フォルダをドラッグ＆ドロップするだけ
- 動作確認: `python extract_first_last_frame.py --check` / `python extract_first_last_frame.py --demo`

解像度・FPS・尺・命名規則の一括 CSV 監査や、4次元 QC チェックボックス付き HTML コンタクトシート生成まで必要な方は、BOOTH の「AI動画制作 Windows自動化ツールボックス Pro」をご覧ください → https://ernestli.booth.pm/
