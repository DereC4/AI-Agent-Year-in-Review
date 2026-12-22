# AI Agent Year in Review

Local-first, zero-dependency year-in-review generator for Antigravity and other local AI coding tools. Reads session logs from disk and outputs a single self-contained HTML story deck (`wrapped.html`).

Live demo (sample data): [wrapped.derekchen.dev](https://wrapped.derekchen.dev)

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
| Cursor (auto) | `state.vscdb` (Win/Mac/Linux), `chats/*/*/store.db`, & `agent-transcripts/**/*.jsonl` |
| OpenCode (auto) | `$OPENCODE_DB`, `%LOCALAPPDATA%\opencode\opencode.db`, `~/.local/share/opencode` |
| Droid / Copilot / Hermes / Grok (auto) | `~/.factory/sessions`, `~/.copilot/session-state/*/events.jsonl`, `~/.hermes`, `Grok Bot` |
| ChatGPT / Claude.ai | `--zip <export.zip>` (`conversations.json` & split `conversations-*.json`) |

Antigravity uses a 3-tier fallback deduplicated by UUID: `transcript.jsonl` (exact `model`, `input_tokens`, `output_tokens`, `cache_read_tokens`, tools, lines written, MCP calls) → `conversations/*.db` (read-only SQLite + varint timestamps for older sessions) → `conversations/*.pb` (legacy count/date). API value is summed per response by model tier using `prices.json` (auto-fetching unknown model IDs from LiteLLM once and caching them locally). A daily step-count diary is cached in `~/.antigravity-wrapped-diary.json`.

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

## Credits

[alibnelsayed](https://github.com/alibnelsayed), [buildingopen](https://github.com/buildingopen), [dkullayappa-8483](https://github.com/dkullayappa-8483), [M1w234](https://github.com/M1w234), [nateherkai](https://github.com/nateherkai), [numman-ali](https://github.com/numman-ali), [Dylan-Nihilo](https://github.com/Dylan-Nihilo), [gulivan](https://github.com/gulivan), [tipsai](https://github.com/tipsai), [raoufb3n](https://github.com/raoufb3n), [natedemoss](https://github.com/natedemoss), [LeonardoDaviti](https://github.com/LeonardoDaviti), [ouerf-man](https://github.com/ouerf-man), [LaXnZ](https://github.com/LaXnZ), [technonium](https://github.com/technonium), [0xpratzyy](https://github.com/0xpratzyy), [MPMyburgh](https://github.com/MPMyburgh), [245678000000](https://github.com/245678000000), [otonashi-labs](https://github.com/otonashi-labs), [iamEtornam](https://github.com/iamEtornam), [ameliennbr](https://github.com/ameliennbr), [h0674](https://github.com/h0674), [alex-lenin](https://github.com/alex-lenin), [mikestangdevs](https://github.com/mikestangdevs), [hech765](https://github.com/hech765), [xiaoqianWX](https://github.com/xiaoqianWX)
