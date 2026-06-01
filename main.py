import time
from anki_bot.config import ANKI_MEDIA, DECK_NAME
from anki_bot.cards import CARDS
from anki_bot.client import anki, create_card


def main() -> None:
    print("=" * 56)
    print("  Anki Card Creator — Sentence + Highlight + Audio")
    print("=" * 56)

    try:
        ver = anki("version")
        print(f"✅ AnkiConnect v{ver} connected.")
    except Exception as e:
        print(f"❌ AnkiConnect not found: {e}")
        return

    if not ANKI_MEDIA.exists():
        print(f"❌ Media folder not found:\n   {ANKI_MEDIA}")
        return

    anki("createDeck", deck=DECK_NAME)

    print(f"📁 Media: {ANKI_MEDIA}")
    print(f"📚 Deck:  {DECK_NAME}")
    print(f"🃏 Cards: {len(CARDS)}")

    ok = err = 0
    for card in CARDS:
        try:
            ok += create_card(card)
        except Exception as e:
            print(f"  ❌ Error: {e}")
            err += 1
        time.sleep(0.4)

    print(f"\n{'─' * 56}")
    print(f"✅ Created: {ok}  |  ⚠️  Skipped/errors: {err}")
    print(f"{'─' * 56}")
    if ok:
        print("Restart Anki to load the new audio files.")


if __name__ == "__main__":
    main()
