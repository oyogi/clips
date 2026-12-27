<div align="center">

# YouTube Clips

**Turn a captioned YouTube video into vertical clips with automatic framing and word highlights.**

![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-3776ab?logo=python&logoColor=white)
[![CI](https://github.com/oyogi/clips/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/oyogi/clips/actions/workflows/ci.yml)
[![License MIT](https://img.shields.io/badge/license-MIT-1a5fb4)](LICENSE)

[Install](#install) · [First clip](#first-clip) · [GPU support](docs/gpu.md) · [Publishing](docs/publishing.md) · [Português](README.pt-BR.md)

</div>

Paste a link in the terminal, use ChatGPT in your browser to pick moments from the captions, then bring the selection back as JSON. FFmpeg renders each clip locally as a **1080 × 1920 MP4**. You can stop there without an API key or a connected YouTube channel.

| Framing | When to use it | Result |
| --- | --- | --- |
| **Faces** | Interviews and conversations | Follows one face or stacks two views with subtitles in the middle. Keeps the full picture for groups and scenes without faces. |
| **Black** | Slides, demos and screen recordings | Fits the whole picture on a black background throughout the clip. |

Faces tracks visible people and cannot identify the active speaker. It holds a layout for at least four seconds to avoid cutting on brief detection changes. The gold highlight estimates word timing from the original captions.

## Install

Use Linux with **Python 3.12+**. Install the following tools through your distribution.

- `ffmpeg` and `ffprobe` with libass, AAC and H.264 support via VA-API, libx264 or libopenh264.
- Node.js or Deno for YouTube downloads.
- `wl-copy`, `xclip`, `xsel` or system Python with GTK 3 for clipboard integration. The terminal prints the prompt if it cannot copy it.

```bash
git clone https://github.com/oyogi/clips.git
cd clips
```

With [uv](https://docs.astral.sh/uv/), run the hardware check and start the interactive session.

```bash
uv run --locked clips.py doctor
uv run --locked clips.py
```

<details>
<summary>Install with pip instead</summary>

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
youtube-clips doctor
youtube-clips
```

With dependencies installed, `python clips.py` and `python -m clipper` also work.

</details>

`doctor` checks encoding and face detection separately. VA-API can encode video even when the face detector runs on the CPU. See [GPU support](docs/gpu.md) for drivers and backend selection.

## First clip

1. Paste a YouTube URL you have permission to reuse. Videos without usable timed captions are skipped.
2. Press Enter for one clip or request up to 100. Pick **Faces** or **Black**.
3. Review the prompt before pasting it into ChatGPT. It includes the video title and timed captions. The source downloads while you select moments.
4. Paste the JSON reply into the terminal. Press **Ctrl+D** or enter `END` on its own line. If the selection fails validation, paste a corrected reply.
5. For a local export, decline the upload offer. Open the new timestamped folder under `output/`.

```text
output/
└── 20261201-143000-123456/
    ├── clip-01.mp4
    └── clip-01.txt
```

The TXT file contains the title, description, hashtags and full source title. When only one clip succeeds, the app also tries to copy that text to your clipboard. The source download and intermediate files are temporary.

## Optional publishing

> [!WARNING]
> Uploads request **public** visibility and are marked **not made for kids**. Automatic mode skips clip review and the final confirmation. Opening the queue can restart pending uploads.

Follow the [YouTube setup and scheduling guide](docs/publishing.md) to connect a Google Desktop OAuth client. Keep credentials outside the repository. In the interactive flow you can review the clips and the schedule before confirming.

All uploads start right away. Scheduled videos stay private until their posting time. Keep the computer online and the MP4s in place until YouTube accepts each upload and schedule. Future times must be at least ten minutes away. A missed schedule fails.

| Command | What it does |
| --- | --- |
| `youtube-clips` | Create clips, then choose whether to publish |
| `youtube-clips doctor` | Test the encoder and face detector |
| `youtube-clips accounts` | Connect, replace or disconnect a channel |
| `youtube-clips queue` | Check uploads, cancel pending jobs or retry failures |
| `youtube-clips auto-setup` | Set the first delay and the interval between posts |
| `youtube-clips auto` | Use Faces and upload the finished clips without review |

With uv, use `uv run --locked clips.py` followed by the same subcommand. Automatic mode still needs the JSON reply you paste in the terminal.

## Development

```bash
uv sync --locked
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked mypy
uv run --locked python -m unittest discover -s tests
uv build
```

The scheduling tests run offline. The wheel and source archive in `dist/` include the face model and license notices. Without uv, install `build` in the virtual environment and run `python -m build`. The [project configuration](pyproject.toml) sets the Ruff and mypy rules.

The bundled [OpenCV YuNet model](https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet) retains its [MIT license and attribution](clipper/assets/LICENSE-YuNet).

[Contributing](CONTRIBUTING.md) · [Report a bug](https://github.com/oyogi/clips/issues/new?template=bug.yml) · [Security](SECURITY.md)
