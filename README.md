# Antigravity Wrapped

Local-first, zero-dependency year-in-review generator for Antigravity and other local AI coding tools. Reads session logs from disk and outputs a single self-contained HTML story deck (`wrapped.html`).

## Requirements

- Python 3.10+ (standard library only, no `pip install` needed)

## Usage

```powershell
python wrapped.py
```

### Options

| Flag | Default | Description |
|---|---|---|
| `-o`, `--out` | `wrapped.html` | Output HTML file path |
| `-y`, `--year` | `2026` | Calendar year to filter logs by |
| `-z`, `--zip` | none | ChatGPT or Claude.ai data export `.zip` (repeatable) |

Examples:

```powershell
python wrapped.py --year 2026 --out my-wrapped.html
python wrapped.py --zip ~/Downloads/chatgpt-export.zip --zip ~/Downloads/claude-export.zip
```

## Data Sources

All parsing runs locally with no network requests:

| Source | Path / Input | What is read |
|---|---|---|
| Antigravity (default) | `~/.gemini/antigravity/brain` | Folder mtimes, `*.md` artifacts, `.system_generated/logs/transcript.jsonl` |
| Claude Code (auto) | `~/.claude/projects/*/*.jsonl` | User/assistant messages and timestamps |
| Codex (auto) | `~/.codex/sessions/**/*.jsonl` | User/assistant payloads and timestamps |
| Gemini CLI (auto) | `~/.gemini/tmp/*/chats/*.json` | Chat messages and timestamps |
| ChatGPT / Claude.ai | `--zip <export.zip>` | `conversations.json` read directly from the archive |

## Controls

- **Navigate:** Click left/right side of the card, or press `ArrowLeft` / `ArrowRight`
- **Pause / Resume:** `Space`, `P`, top-right `❚❚` button, or press-and-hold on the card
- **Audio:** `M` or top-right `🔊` button (Web Audio synth chime, unmuted by default)
- **Export (final slide):** `Copy summary`, `Save PNG` (`1080x1920` canvas export), `Print`, and 4 theme color swatches

## Project Structure

- `wrapped.py` — CLI entry point
- `stats.py` — Brain directory scanner, transcript parser, streak/pacing/token/cost aggregation
- `adapters.py` — Normalized log readers for Claude Code, Codex, Gemini CLI, and export zips
- `template.py` — Self-contained HTML/CSS/JS story renderer

## Privacy

- Nothing is uploaded or sent over the network; all stats are baked as JSON into `wrapped.html`.
- `wrapped.html` is listed in `.gitignore`.
- If sharing `wrapped.html` publicly, note that the **Receipts** slide displays short snippets of your earliest and longest session prompts (the `Save PNG` card omits all prompts).
