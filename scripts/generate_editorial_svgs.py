#!/usr/bin/env python3
"""Gera os SVGs editoriais adaptativos (Dark & Light) do perfil @NoctuaCoder."""

from pathlib import Path

OUT = Path("/home/alana/Projetos/NoctuaCoder/assets/editorial")
OUT.mkdir(parents=True, exist_ok=True)

THEMES = {
    "dark": {
        "bg": "#0B1018",
        "bg2": "#121A26",
        "card": "#101722",
        "border": "#263244",
        "border_hi": "#E8A24A",
        "ink": "#F4EFE6",
        "muted": "#9AA8BC",
        "accent": "#E8A24A",
        "accent2": "#B9A7E8",
        "pill_bg": "#182334",
        "dot": "#2A374C",
        "glow": "0.26",
    },
    "light": {
        "bg": "#F7F4EE",
        "bg2": "#EFEAE0",
        "card": "#FBF9F5",
        "border": "#DDD4C6",
        "border_hi": "#B86B1B",
        "ink": "#1C1917",
        "muted": "#665E54",
        "accent": "#B86B1B",
        "accent2": "#5B4B8A",
        "pill_bg": "#ECE5D8",
        "dot": "#D6CDBC",
        "glow": "0.14",
    },
}


def make_hero(mode: str, t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 340" width="1200" height="340">
  <defs>
    <linearGradient id="bg-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg']}"/>
      <stop offset="100%" stop-color="{t['bg2']}"/>
    </linearGradient>
    <radialGradient id="amber-{mode}" cx="82%" cy="28%" r="48%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="{t['glow']}"/>
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="lav-{mode}" cx="14%" cy="84%" r="42%">
      <stop offset="0%" stop-color="{t['accent2']}" stop-opacity="{t['glow']}"/>
      <stop offset="100%" stop-color="{t['accent2']}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dots-{mode}" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.1" fill="{t['dot']}" opacity="0.55"/>
    </pattern>
  </defs>

  <rect width="1200" height="340" rx="18" fill="url(#bg-{mode})"/>
  <rect width="1200" height="340" rx="18" fill="url(#dots-{mode})"/>
  <rect width="1200" height="340" rx="18" fill="url(#amber-{mode})"/>
  <rect width="1200" height="340" rx="18" fill="url(#lav-{mode})"/>
  <rect x="1" y="1" width="1198" height="338" rx="17" fill="none" stroke="{t['border']}" stroke-width="1.5"/>

  <!-- Top editorial hairline & metadata -->
  <text x="56" y="54" font-family="JetBrains Mono, DejaVu Sans Mono, monospace" font-size="13" font-weight="700" letter-spacing="3" fill="{t['accent']}">NOCTUA LAB  ·  OPEN SOURCE  ·  EST. 2018</text>
  <text x="1144" y="54" text-anchor="end" font-family="JetBrains Mono, DejaVu Sans Mono, monospace" font-size="13" letter-spacing="2" fill="{t['muted']}">CACHYOS · WAYLAND · RUST · PYTHON</text>
  <line x1="56" y1="74" x2="1144" y2="74" stroke="{t['border']}" stroke-width="1"/>

  <!-- Main editorial title -->
  <text x="56" y="158" font-family="DejaVu Serif, Georgia, serif" font-size="68" font-weight="700" fill="{t['ink']}">Alana</text>
  <text x="292" y="158" font-family="JetBrains Mono, DejaVu Sans Mono, monospace" font-size="24" fill="{t['muted']}">/ @NoctuaCoder</text>

  <text x="56" y="206" font-family="DejaVu Sans, sans-serif" font-size="22" fill="{t['muted']}">Building quiet Linux systems, Docker-isolated local AI runtimes,</text>
  <text x="56" y="238" font-family="DejaVu Sans, sans-serif" font-size="22" fill="{t['muted']}">and analog-inspired interfaces crafted for autonomy.</text>

  <!-- Minimalist bottom craft tags -->
  <g transform="translate(56, 268)">
    <rect x="0" y="0" width="164" height="34" rx="8" fill="{t['pill_bg']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="82" y="22" text-anchor="middle" font-family="JetBrains Mono, DejaVu Sans Mono, monospace" font-size="13" font-weight="700" fill="{t['ink']}">LINUX / NIRI</text>

    <rect x="176" y="0" width="162" height="34" rx="8" fill="{t['pill_bg']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="257" y="22" text-anchor="middle" font-family="JetBrains Mono, DejaVu Sans Mono, monospace" font-size="13" font-weight="700" fill="{t['ink']}">LOCAL AI</text>

    <rect x="350" y="0" width="186" height="34" rx="8" fill="{t['pill_bg']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="443" y="22" text-anchor="middle" font-family="JetBrains Mono, DejaVu Sans Mono, monospace" font-size="13" font-weight="700" fill="{t['accent']}">RUST &amp; PYTHON</text>
  </g>

  <!-- Right-side geometric Noctua crescent & owl mark -->
  <g transform="translate(970, 195)">
    <circle cx="0" cy="0" r="88" fill="none" stroke="{t['border']}" stroke-width="1.2" stroke-dasharray="4 6"/>
    <circle cx="0" cy="0" r="64" fill="{t['card']}" stroke="{t['accent']}" stroke-opacity="0.55" stroke-width="1.5"/>
    <!-- Stylized minimalist owl eyes + geometric beak + crescent -->
    <path d="M -28 -26 L -14 -14 L 0 -22 L 14 -14 L 28 -26" fill="none" stroke="{t['ink']}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
    <circle cx="-18" cy="0" r="12" fill="none" stroke="{t['ink']}" stroke-width="2.6"/>
    <circle cx="18" cy="0" r="12" fill="none" stroke="{t['ink']}" stroke-width="2.6"/>
    <circle cx="-18" cy="0" r="4.5" fill="{t['accent']}"/>
    <circle cx="18" cy="0" r="4.5" fill="{t['accent']}"/>
    <path d="M -5 14 L 0 23 L 5 14 Z" fill="{t['accent']}"/>
    <!-- Stars -->
    <circle cx="-80" cy="-58" r="2.2" fill="{t['accent']}"/>
    <circle cx="76" cy="-46" r="2.5" fill="{t['accent2']}"/>
    <circle cx="66" cy="64" r="2.0" fill="{t['accent']}"/>
  </g>
</svg>
"""


CARDS = [
    (
        "card-noctua-niri",
        "01 · WAYLAND DESKTOP",
        "noctua-niri",
        "Modern Niri dotfiles suite with spring physics animations, Quickshell widgets & Noctua ergonomics.",
        ["QML", "NIRI", "MIT LICENSE"],
    ),
    (
        "card-arbiterai",
        "02 · LOCAL AI RUNTIME",
        "ArbiterAI",
        "Docker-isolated local coding agents that plan tasks, invoke tools & run safely in ephemeral sandboxes.",
        ["PYTHON", "DOCKER", "MIT LICENSE"],
    ),
    (
        "card-voidkitty",
        "03 · LLM TOOLING",
        "voidkitty-llm",
        "High-performance Rust CLI for pulling GGUF models, managing llama.cpp & local OpenAI-compatible APIs.",
        ["RUST", "GGUF / LLAMA.CPP", "MIT LICENSE"],
    ),
    (
        "card-oss",
        "04 · UPSTREAM OPEN SOURCE",
        "vyncint/termlens",
        "Upstream Rust contributions to headless PTY testing — control-sequence escaping, docs & regression tests.",
        ["RUST", "MERGED PRS", "DCO VERIFIED"],
    ),
]


def make_card(mode: str, t: dict[str, str], label: str, title: str, desc: str, tags: list[str]) -> str:
    # Quebra descrição em 2 linhas elegantes (~50 chars)
    words = desc.split()
    l1, l2 = [], []
    for w in words:
        if len(" ".join(l1 + [w])) <= 52 and not l2:
            l1.append(w)
        else:
            l2.append(w)
    line1 = " ".join(l1).replace("&", "&amp;")
    line2 = " ".join(l2).replace("&", "&amp;")

    pills = []
    px = 36
    for i, tg in enumerate(tags):
        pw = max(72, len(tg) * 9 + 26)
        col = t["accent"] if i == 0 else t["muted"]
        pills.append(
            f'<rect x="{px}" y="196" width="{pw}" height="28" rx="6" fill="{t["pill_bg"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<text x="{px + pw / 2:.1f}" y="214" text-anchor="middle" font-family="JetBrains Mono, DejaVu Sans Mono, monospace" font-size="11.5" font-weight="700" fill="{col}">{tg}</text>'
        )
        px += pw + 10

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 250" width="580" height="250">
  <rect width="580" height="250" rx="16" fill="{t['card']}"/>
  <rect x="1" y="1" width="578" height="248" rx="15" fill="none" stroke="{t['border']}" stroke-width="1.5"/>
  <rect x="36" y="0" width="76" height="4" rx="2" fill="{t['accent']}"/>

  <text x="36" y="44" font-family="JetBrains Mono, DejaVu Sans Mono, monospace" font-size="12" font-weight="700" letter-spacing="2" fill="{t['accent']}">{label}</text>
  <text x="544" y="44" text-anchor="end" font-family="JetBrains Mono, DejaVu Sans Mono, monospace" font-size="16" fill="{t['muted']}">↗</text>

  <text x="36" y="96" font-family="DejaVu Serif, Georgia, serif" font-size="34" font-weight="700" fill="{t['ink']}">{title}</text>

  <text x="36" y="136" font-family="DejaVu Sans, sans-serif" font-size="16.5" fill="{t['muted']}">{line1}</text>
  <text x="36" y="162" font-family="DejaVu Sans, sans-serif" font-size="16.5" fill="{t['muted']}">{line2}</text>

  {''.join(pills)}
</svg>
"""


def make_88x31(mode: str, t: dict[str, str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 88 31" width="88" height="31">
  <rect width="88" height="31" rx="4" fill="{t['card']}"/>
  <rect x="0.75" y="0.75" width="86.5" height="29.5" rx="3.25" fill="none" stroke="{t['accent']}" stroke-width="1.5"/>
  <circle cx="13" cy="15.5" r="4" fill="{t['accent']}"/>
  <text x="23" y="19.5" font-family="JetBrains Mono, DejaVu Sans Mono, monospace" font-size="10" font-weight="700" letter-spacing="0.8" fill="{t['ink']}">NOCTUA</text>
</svg>
"""


for mode, theme in THEMES.items():
    (OUT / f"hero-{mode}.svg").write_text(make_hero(mode, theme), encoding="utf-8")
    (OUT / f"88x31-{mode}.svg").write_text(make_88x31(mode, theme), encoding="utf-8")
    for slug, label, title, desc, tags in CARDS:
        (OUT / f"{slug}-{mode}.svg").write_text(make_card(mode, theme, label, title, desc, tags), encoding="utf-8")

print("Generated", len(list(OUT.glob("*.svg"))), "adaptive editorial SVGs in", OUT)
