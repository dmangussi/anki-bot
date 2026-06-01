import re

FRONT_CSS = """<style>
.anki-front{font-family:'Segoe UI',Arial,sans-serif;padding:24px;max-width:560px;margin:0 auto}
.face-label{font-size:10px;letter-spacing:2px;color:#888;text-transform:uppercase;margin-bottom:10px}
.sentence-en{font-size:22px;font-weight:500;line-height:1.45;color:#1a1a2e;margin-bottom:6px}
.night-mode .sentence-en{color:#e4e4f0}
.highlight{background:rgba(91,140,255,.18);color:#2f5fd4;border-radius:4px;padding:0 4px;font-weight:600}
.night-mode .highlight{color:#7ba8ff;background:rgba(91,140,255,.25)}
.tags-row{display:flex;gap:5px;flex-wrap:wrap}
.tag{font-size:10px;font-family:monospace;padding:2px 8px;border-radius:4px}
.tag-level{background:#e8f0fe;color:#1a56db;border:1px solid #c3d9ff}
.tag-type{background:#fef3e2;color:#92400e;border:1px solid #fed7aa}
.tag-topic{background:#ecfdf5;color:#065f46;border:1px solid #a7f3d0}
.night-mode .tag-level{background:#1e2d5e;color:#7ba8ff;border-color:#2a3f7a}
.night-mode .tag-type{background:#3d2000;color:#f4a742;border-color:#6b3c00}
.night-mode .tag-topic{background:#062820;color:#3ecf8e;border-color:#065f46}
</style>"""

BACK_CSS = """<style>
.anki-back{font-family:'Segoe UI',Arial,sans-serif;padding:24px;max-width:560px;margin:0 auto}
.mini-box{background:#f6f6fb;border:1px solid #e0e0ee;border-radius:8px;padding:10px 12px}
.night-mode .mini-box{background:#1a1a28;border-color:#2a2a40}
.mini-label{font-size:9px;letter-spacing:1.5px;color:#888;text-transform:uppercase;margin-bottom:5px}
.mini-text{font-size:13px;line-height:1.5;color:#1a1a2e}
.night-mode .mini-text{color:#d4d4ee}
.mini-text em{color:#b45309;font-style:italic}
.night-mode .mini-text em{color:#f4a742}
.examples-box{background:#f6f6fb;border:1px solid #e0e0ee;border-radius:8px;padding:10px 12px;margin-bottom:10px}
.night-mode .examples-box{background:#1a1a28;border-color:#2a2a40}
.example-line{font-size:13px;color:#1a1a2e;padding:3px 0;border-bottom:1px solid #ebebf5;line-height:1.5}
.night-mode .example-line{color:#d4d4ee;border-color:#2a2a40}
.example-line:last-child{border-bottom:none}
.highlight{background:rgba(91,140,255,.18);color:#2f5fd4;border-radius:4px;padding:0 4px;font-weight:600}
.night-mode .highlight{color:#7ba8ff;background:rgba(91,140,255,.25)}
.pitfall{display:flex;gap:8px;background:#fff5f5;border:1px solid #ffc9c9;border-radius:8px;padding:10px 12px;font-size:12px;color:#9b1c1c}
.night-mode .pitfall{background:#2d0a0a;border-color:#6b2020;color:#ff9e9e}
.pitfall-icon{flex-shrink:0}
</style>"""


def _apply_highlight(text: str, phrase: str) -> str:
    return re.sub(
        rf"({re.escape(phrase)})",
        r'<span class="highlight">\1</span>',
        text,
        flags=re.IGNORECASE,
    )


def build_front(card: dict, audio_fname: str) -> str:
    highlighted = _apply_highlight(card["sentence_en"], card["highlight"])
    return f"""{FRONT_CSS}
<div class="anki-front">
  <div class="face-label">🇺🇸 english</div>
  <div class="sentence-en">{highlighted}</div>
  <div class="tags-row">
    <span class="tag tag-level">{card.get('level', 'B2')}</span>
    <span class="tag tag-type">{card.get('type', 'expression')}</span>
    <span class="tag tag-topic">{card.get('topic', 'general')}</span>
  </div>
</div>"""


def build_back(card: dict) -> str:
    highlight    = card["highlight"]
    highlight_pt = card.get("highlight_pt", "")

    examples_html = "\n".join(
        f'  <div class="example-line">{_apply_highlight(ex, highlight)}</div>'
        for ex in card.get("examples", [])
    )

    sentence_pt = (
        _apply_highlight(card["sentence_pt"], highlight_pt)
        if highlight_pt
        else card["sentence_pt"]
    )

    return f"""{BACK_CSS}
<div class="anki-back">
  <div style="font-size:22px;font-weight:500;color:#1a1a2e;margin-bottom:10px">{sentence_pt}</div>
  <div class="mini-box" style="margin-bottom:10px">
    <div class="mini-label">Significado</div>
    <div class="mini-text">{card.get('meaning', '')}</div>
  </div>
  <div class="examples-box">
    <div class="mini-label" style="margin-bottom:6px">Mais exemplos</div>
{examples_html}
  </div>
  <div class="mini-box" style="margin-bottom:10px">
    <div class="mini-label">Estrutura</div>
    <div class="mini-text"><em>{card.get('structure', '')}</em></div>
  </div>
  <div class="pitfall">
    <span class="pitfall-icon">⚠️</span>
    <span>{card.get('pitfall', '')}</span>
  </div>
</div>"""
