"""Build the project cards shown in README.md.

Run: python3 scripts/build_cards.py
Writes assets/cards/<slug>-light.svg and <slug>-dark.svg. Edit PROJECTS to change a card.
Description lines are wrapped by hand: about 55 characters for a half card, 115 for the wide one.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets" / "cards"

LANG_COLOURS = {"Python": "#3572A5", "TypeScript": "#3178c6", "JavaScript": "#f1e05a"}

THEMES = {
    "light": dict(bg="#ffffff", border="#d0d7de", title="#1f2328", text="#59636e",
                  win_bg="#fff8c5", win_fg="#7d4e00", tag_bg="#f6f8fa", tag_fg="#59636e"),
    "dark": dict(bg="#0d1117", border="#30363d", title="#e6edf3", text="#9198a1",
                 win_bg="#2e2a0f", win_fg="#e3b341", tag_bg="#161b22", tag_fg="#9198a1"),
}

PROJECTS = [
    dict(slug="aegis999", wide=True, title="Aegis999",
         badge="Gigabyte × NVIDIA DGX Spark Hackathon", win=False,
         lines=["AI decision support for 999 ambulance dispatch in Greater KL: speech triage, unit ranking, OSRM routing,",
                "VLM scene handoffs and hospital pre-alerts. Runs on NVIDIA DGX Spark; a human confirms every high-impact call."],
         lang="Python", stack="Nemotron · OSRM · sentence-transformers"),
    dict(slug="hacklab", title="Market Intelligence Platform",
         badge="🥉 3rd Place · AmBank HackLab 2.0", win=True,
         lines=["Multi-agent RAG system that turns Malaysian market",
                "filings into cited insights, automating 60% of",
                "manual financial analysis."],
         lang="Python", stack="FastAPI · Milvus"),
    dict(slug="mst-golf", title="MST Golf Arena",
         badge="🏆 Top 3 + 2× Sponsors' Choice · Figma Make-a-thon", win=True,
         lines=["Product prototype for MST Golf Arena, designed",
                "and built end to end in Figma Make."],
         lang="TypeScript", stack="React · Vite"),
    dict(slug="maustudy", title="MauStudy",
         badge="▶ Live · brillion-nine.vercel.app", win=False,
         lines=["Pixel-art SPM revision game in BM and English:",
                "answer right to boost from toy bike to spaceship.",
                "Spaced repetition and live multiplayer rooms."],
         lang="JavaScript", stack="GSAP · Cloudflare Durable Objects"),
    dict(slug="hcam-neumf", title="HCAM-NeuMF",
         badge="Final Year Project · Lancaster University", win=False,
         lines=["Context-aware recommender benchmark on Yelp:",
                "MF vs NeuMF vs a hierarchical context-aware",
                "NeuMF, tuned with Bayesian optimisation."],
         lang="Python", stack="PyTorch · scikit-optimize"),
]

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"


def badge_width(text: str) -> float:
    # Rough width of 11px semibold text; emoji count double.
    return sum(13 if ord(c) > 0x2000 and c not in "×·▶'" else 6.2 for c in text) + 18


def card(p: dict, t: dict) -> str:
    w, h = (840, 180) if p.get("wide") else (412, 180)
    bw = badge_width(p["badge"])
    bg, fg = (t["win_bg"], t["win_fg"]) if p["win"] else (t["tag_bg"], t["tag_fg"])
    desc = "".join(
        f'<text x="20" y="{92 + i * 19}" class="d">{escape(line)}</text>' for i, line in enumerate(p["lines"])
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>
text {{ font-family: {FONT}; }}
.t {{ font-size: 18px; font-weight: 600; fill: {t['title']}; }}
.b {{ font-size: 11px; font-weight: 600; fill: {fg}; }}
.d {{ font-size: 13px; fill: {t['text']}; }}
.l {{ font-size: 12px; fill: {t['text']}; }}
</style>
<clipPath id="c"><rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="8"/></clipPath>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="8" fill="{t['bg']}" stroke="{t['border']}"/>
<rect x="0" y="0" width="{w}" height="3" fill="{LANG_COLOURS[p['lang']]}" clip-path="url(#c)"/>
<text x="20" y="38" class="t">{escape(p['title'])}</text>
<rect x="20" y="50" width="{bw:.0f}" height="20" rx="10" fill="{bg}" stroke="{fg}" stroke-opacity="0.25"/>
<text x="30" y="64" class="b">{escape(p['badge'])}</text>
{desc}
<circle cx="25" cy="{h - 22}" r="5" fill="{LANG_COLOURS[p['lang']]}"/>
<text x="36" y="{h - 18}" class="l">{escape(p['lang'])} · {escape(p['stack'])}</text>
</svg>
"""


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for p in PROJECTS:
        for name, theme in THEMES.items():
            (OUT / f"{p['slug']}-{name}.svg").write_text(card(p, theme), encoding="utf-8")
    print(f"wrote {len(PROJECTS) * len(THEMES)} cards to {OUT}")


if __name__ == "__main__":
    main()
