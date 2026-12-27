# Contributing

Bug reports, ideas and pull requests are welcome. For a larger change, open an issue first.

## Set up

Install the [Linux dependencies](README.md#install) and [uv](https://docs.astral.sh/uv/).
Clone the repository and check the video tools before starting a session.

```bash
git clone https://github.com/oyogi/clips.git
cd clips
uv sync --locked
uv run --locked clips.py doctor
```

To [export a first clip](README.md#first-clip), run `uv run --locked clips.py`
and decline the upload offer. Local exports and the scheduling tests work
without a YouTube account.

## Before a pull request

| Check | Command |
| --- | --- |
| Lint | `uv run --locked ruff check .` |
| Format | `uv run --locked ruff format --check .` |
| Types | `uv run --locked mypy` |
| Schedule (offline) | `uv run --locked python -m unittest discover -s tests` |
| Packages | `uv build` |

- Export a clip if the change affects downloading, framing, subtitles or rendering, and
  say which video tools you used.
- For changes to publishing, describe what you tested offline. If you also test
  a real upload, use your own channel and review the [publishing guide](docs/publishing.md).
  Uploads are public.
- Never commit credentials, source videos or exported clips.
- Use [Conventional Commits](https://www.conventionalcommits.org), such as `fix(framing): …`.
