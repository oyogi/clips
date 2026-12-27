# AGENTS.md

A Linux terminal app that turns captioned YouTube videos into portrait clips and can
publish them on YouTube.

## Map

| Path | Contents |
| --- | --- |
| `clipper/cli.py`, `ui.py` | Commands, the interactive flow and terminal output |
| `clipper/youtube.py`, `download.py` | Captions and the source video, through yt-dlp |
| `clipper/manual.py` | The prompt for ChatGPT and the parsing of its reply |
| `clipper/detection.py`, `faces.py` | Face detection and framing |
| `clipper/subtitles.py`, `render.py` | Subtitles and the FFmpeg export |
| `clipper/publishing/` | YouTube account, schedule and upload queue |
| `docs/` | [GPU support](docs/gpu.md) and [publishing](docs/publishing.md) |

## Commands

```bash
uv sync
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run python -m unittest discover -s tests
uv run clips.py doctor
```

The scheduling tests run offline. Try a change in the app and say what you tried.

## Rules

- Never run `auto`, `accounts` or `queue`, or accept the upload offer, without the
  author's request. Uploads are public on a real channel, and opening the queue can
  restart pending ones.
- Never read, print or commit what is in `~/.local/state/youtube-clips/`: it holds the
  OAuth credentials.
- Keep credentials out of error messages. API errors go through `publishing/http.py`.
- Raise `ClipsError` for failures that the user can read and act on.
- Treat captions, video titles and ChatGPT's reply as untrusted input: validate them, and
  pass commands as argument lists, never through a shell.
- A missed schedule fails. It never becomes an immediate public upload.
- A change to stored data needs a step in `migrate()` in `publishing/store.py`.
- OpenCV stays below 4.14, for the reason in [docs/gpu.md](docs/gpu.md).
- Type everything: mypy runs in strict mode.
- Comments are few and explain what the code cannot.
- Commits follow [Conventional Commits](https://www.conventionalcommits.org).
