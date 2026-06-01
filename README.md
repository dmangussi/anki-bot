# anki-bot

Python script that batch-creates Anki flashcards for English phrasal verbs with styled HTML and auto-generated TTS audio.

## Requirements

- [Anki](https://apps.ankiweb.net/) open with the [AnkiConnect](https://ankiweb.net/shared/info/2055492159) add-on installed
- Python 3.10+

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Anki must be open and AnkiConnect listening on `http://localhost:8765`.

## Project structure

```
anki-bot/
├── anki_bot/
│   ├── config.py       # constants: deck, model, media path, TTS settings
│   ├── cards.py        # CARDS list — all flashcard data lives here
│   ├── templates.py    # HTML/CSS templates + build_front() / build_back()
│   ├── audio.py        # TTS audio generation via gTTS
│   └── client.py       # AnkiConnect JSON-RPC wrapper + create_card()
├── main.py             # entry point
├── requirements.txt
└── .gitignore
```

## Adding cards

Open [anki_bot/cards.py](anki_bot/cards.py) and append a dict to the `CARDS` list:

```python
{
    "sentence_en":  "We ended up rewriting the entire service from scratch.",
    "highlight":    "ended up",               # phrasal verb (highlighted in blue)
    "sentence_pt":  "Acabamos reescrevendo o serviço inteiro do zero.",
    "highlight_pt": "Acabamos",               # Portuguese equivalent (also highlighted)
    "meaning":      "end up = acabar fazendo algo (resultado não planejado)",
    "structure":    "end up + verbo -ing",
    "examples": [
        "I ended up working through the weekend to meet the deadline.",
        "They ended up choosing a completely different architecture.",
    ],
    "pitfall": "Nunca use infinitivo: 'ended up to rewrite' está errado — sempre -ing.",
    "level": "B1", "type": "phrasal verb", "topic": "trabalho",
}
```

The script skips duplicates (`allowDuplicate: False`), so re-running is safe.

## Configuration

All constants are in [anki_bot/config.py](anki_bot/config.py):

| Constant | Default | Description |
|---|---|---|
| `DECK_NAME` | `"English"` | Target Anki deck |
| `MODEL_NAME` | `"Basic"` | Note type |
| `ANKI_MEDIA` | `%APPDATA%/Anki2/User 1/collection.media` | Anki media folder (Windows) |
| `TTS_LANG` | `"en"` | gTTS language |
| `TTS_SLOW` | `False` | Slow speech mode |

## Card layout

**Front** — English sentence with the phrasal verb highlighted in blue, level/type/topic tags, and auto-play audio.

**Back** — Portuguese translation (equivalent highlighted), meaning, grammar structure, extra examples with the same highlight, and a common-mistake warning.
