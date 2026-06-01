# CLAUDE.md

This file provides guidance to Claude Code when working with this repository.

## Running the project

```bash
pip install -r requirements.txt
python main.py
```

Requires Anki to be open with the [AnkiConnect](https://ankiweb.net/shared/info/2055492159) add-on installed and listening on `http://localhost:8765`.

## Architecture

The project is a Python package (`anki_bot/`) with a single entry point (`main.py`).

**Module responsibilities:**

| File | Responsibility |
|---|---|
| `anki_bot/config.py` | All constants — deck name, media path, TTS settings |
| `anki_bot/cards.py` | `CARDS` list — all flashcard content lives here |
| `anki_bot/templates.py` | `FRONT_CSS`, `BACK_CSS`, `build_front()`, `build_back()` |
| `anki_bot/audio.py` | `generate_audio()`, `audio_path()`, `safe_filename()` |
| `anki_bot/client.py` | `anki()` JSON-RPC wrapper, `create_card()` orchestrator |
| `main.py` | `main()` — connects to Anki, iterates CARDS, prints results |

**Data flow:**
1. `CARDS` in `cards.py` — each dict holds all card content
2. `create_card()` in `client.py` — orchestrates audio generation, media upload (`storeMediaFile`), and note creation (`addNote`)
3. `audio_path()` + `generate_audio()` — produce an MP3 written to `ANKI_MEDIA`
4. `build_front()` / `build_back()` — render self-contained HTML+CSS strings; highlights are applied via `_apply_highlight()` using regex substitution
5. `anki()` — thin JSON-RPC wrapper around AnkiConnect

**To add new cards:** append a dict to `CARDS` in `anki_bot/cards.py`. The script skips duplicates (`allowDuplicate: False`).
