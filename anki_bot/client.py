import requests
from anki_bot.config import ANKI_URL, DECK_NAME, MODEL_NAME, TAGS
from anki_bot.templates import build_front, build_back
from anki_bot.audio import audio_path, generate_audio


def anki(action: str, **params):
    payload = {"action": action, "version": 6, "params": params}
    r = requests.post(ANKI_URL, json=payload, timeout=10)
    r.raise_for_status()
    result = r.json()
    if result.get("error"):
        raise RuntimeError(f"AnkiConnect [{action}]: {result['error']}")
    return result["result"]


def create_card(card: dict) -> bool:
    sentence          = card["sentence_en"]
    fname, fpath      = audio_path(card["highlight"])

    label = f'"{sentence[:52]}..."' if len(sentence) > 52 else f'"{sentence}"'
    print(f"\n  📝 {label}")
    print(f"  🔊 Audio → {fname}")

    generate_audio(sentence, fpath)
    anki("storeMediaFile", filename=fname, path=fpath)

    front = f"[sound:{fname}]\n" + build_front(card, fname)
    back  = build_back(card)

    note = {
        "deckName":  DECK_NAME,
        "modelName": MODEL_NAME,
        "fields":    {"Front": front, "Back": back},
        "tags":      TAGS + [card.get("level", ""), card.get("type", ""), card.get("topic", "")],
        "options":   {"allowDuplicate": False},
    }

    result = anki("addNote", note=note)
    if result:
        print(f"  ✅ Created (ID: {result})")
        return True
    print("  ⚠️  Duplicate or error — skipped.")
    return False
