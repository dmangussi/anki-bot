import re
from anki_bot.config import ANKI_MEDIA, TTS_LANG, TTS_SLOW


def safe_filename(text: str) -> str:
    clean = re.sub(r"[^\w\s-]", "", text).strip()
    return re.sub(r"\s+", "_", clean).lower()


def audio_path(highlight: str) -> tuple[str, str]:
    """Return (filename, absolute_path) for a card's audio file."""
    fname = f"anki_{safe_filename(highlight)}.mp3"
    return fname, str(ANKI_MEDIA / fname)


def generate_audio(text: str, filepath: str) -> None:
    from gtts import gTTS
    gTTS(text=text, lang=TTS_LANG, slow=TTS_SLOW).save(filepath)
