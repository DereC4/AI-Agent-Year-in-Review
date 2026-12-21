# AI Agent Year in Review

Local-first, zero-dependency year-in-review generator for Antigravity and other local AI coding tools. Reads session logs from disk and outputs a single self-contained HTML story deck (`wrapped.html`).

## Requirements

- Python 3.10+ (standard library only, no `pip install` needed; optional `ffmpeg` for `--video`)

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
| `-l`, `--lang` | `en` | UI language (`en`, `es`, `zh`) |
| `--anon` | off | Mask project names with codenames and redact prompt receipts |
| `--json` | off | Print summary JSON to stdout instead of generating HTML |
| `--cli` | off | Print an ANSI-colored slideshow directly in the terminal |
| `--video` | off | Render `wrapped.mp4` via `ffmpeg` if installed |
| `--serve [port]` | `8765` | Serve `wrapped.html` over your local LAN for mobile viewing |

### URL Query Flags

- `?mute=1` — start with audio muted
- `?demo=1` — preview the deck with sample demo data

## Data Sources

All parsing runs locally with no network requests:

| Source | Path / Input |
|---|---|
| Antigravity (default) | `~/.gemini/antigravity/brain`, `antigravity-cli`, `antigravity-ide` |
| Claude Code (auto) | `$CLAUDE_CONFIG_DIR` or `~/.claude/projects/*/*.jsonl` |
| Codex (auto) | `$CODEX_HOME` or `~/.codex/{sessions,archived_sessions}/**/*.jsonl` |
| Gemini CLI (auto) | `$GEMINI_CLI_HOME/.gemini` or `~/.gemini/tmp/*/chats/*.json*` |
| Cursor (auto) | `state.vscdb` (Win/Mac/Linux) & `~/.cursor/projects/*/agent-transcripts/**/*.jsonl` |
| OpenCode (auto) | `$OPENCODE_DB`, `%LOCALAPPDATA%\opencode\opencode.db`, `~/.local/share/opencode` |
| Droid / Copilot / Hermes / Grok (auto) | `~/.factory/sessions`, `~/.copilot/session-state/*/events.jsonl`, `~/.hermes`, `Grok Bot` |
| ChatGPT / Claude.ai | `--zip <export.zip>` (`conversations.json` & split `conversations-*.json`) |

Antigravity transcripts provide exact `model`, `input_tokens`, `output_tokens`, and `cache_read_tokens` counts alongside tool calls, lines written, and MCP calls. A daily step-count diary is cached in `~/.antigravity-wrapped-diary.json` so rotated logs are preserved across years.

## Controls

- **Navigate:** Click left/right side of the card, swipe left/right on touch screens, or press `ArrowLeft` / `ArrowRight`
- **Pause / Resume:** `Space`, `P`, `❚❚`, or press-and-hold on the card
- **Audio:** `M` or `🔊` (Web Audio synth chime, unmuted by default)
- **Theme:** `T`, `🎨`, or the 4 color dots (switches the entire deck palette)
- **Dashboard View:** `D` or `⊞` (toggles between Story mode and full Dashboard grid)
- **Export (final slide):** `Copy`, `Story PNG` (`1080x1920`), `Square PNG` (`1080x1080`), `Print`

## Project Structure

- `wrapped.py` — CLI entry point (`HTML`, `--cli`, `--json`, `--video`, `--serve`)
- `stats.py` — Brain scanner, transcript parser, models/tokens/projects/skills/domains/diary aggregation
- `adapters.py` — Normalized readers for Claude Code, Codex, Gemini CLI, Cursor, OpenCode, Droid, Copilot, Hermes, Grok, and export zips
- `template.py` — Self-contained HTML/CSS/JS story & dashboard renderer
