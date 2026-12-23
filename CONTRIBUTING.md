# Contributing

Bug reports, ideas and pull requests are welcome. For a larger change, open an issue first.

## Set up

Install the [requirements](README.md#requirements) and [uv](https://docs.astral.sh/uv/), then run:

```bash
git clone https://github.com/oyogi/clips.git
cd clips
uv sync
uv run clips.py
```

## Before a pull request

| Check | Command |
| --- | --- |
| Lint | `uv run ruff check .` |
| Format | `uv run ruff format --check .` |
| Types | `uv run mypy` |
| Schedule (offline) | `uv run python -m unittest discover -s tests` |
| Video tools | `uv run clips.py doctor` |

- Export a clip if the change affects downloading, framing, subtitles or rendering, and
  say which video tools you used.
- Try publishing changes on a channel of your own. Uploads are public.
- Never commit credentials, source videos or exported clips.
- Use [Conventional Commits](https://www.conventionalcommits.org), such as `fix(framing): …`.
