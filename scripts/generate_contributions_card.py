#!/usr/bin/env python3
"""Generate rose-wine GitHub contribution graph SVGs for NoctuaCoder."""

from __future__ import annotations

import json
import os
import subprocess
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"

PALETTE = {
    "bg": "#24121f",
    "border": "#825655",
    "title": "#f8e7cf",
    "label": "#d6aa9e",
    "handle": "#b9d4dc",
    "levels": {
        "NONE": "#382330",
        "FIRST_QUARTILE": "#70334e",
        "SECOND_QUARTILE": "#9d4965",
        "THIRD_QUARTILE": "#ca7088",
        "FOURTH_QUARTILE": "#edabaf",
    },
}

LEVEL_ORDER = [
    "NONE",
    "FIRST_QUARTILE",
    "SECOND_QUARTILE",
    "THIRD_QUARTILE",
    "FOURTH_QUARTILE",
]

LOCALE = {
    "en": {
        "title": "{total:,} contributions in the last year",
        "months": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
        "days": {1: "Mon", 3: "Wed", 5: "Fri"},
        "less": "Less",
        "more": "More",
        "output": ASSETS_DIR / "contributions-en.svg",
    },
    "pt": {
        "title": "{total:,} contribuições no último ano",
        "months": ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"],
        "days": {1: "Seg", 3: "Qua", 5: "Sex"},
        "less": "Menos",
        "more": "Mais",
        "output": ASSETS_DIR / "contributions-pt.svg",
    },
}

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
            contributionLevel
            weekday
          }
        }
      }
    }
  }
}
"""


def fetch_calendar(login: str) -> dict:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": login}}).encode("utf-8")
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=payload,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "User-Agent": "NoctuaCoder-Contributions-Card",
            },
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    else:
        proc = subprocess.run(
            ["gh", "api", "graphql", "-f", f"query={GRAPHQL_QUERY}", "-f", f"login={login}"],
            check=True,
            capture_output=True,
            text=True,
        )
        data = json.loads(proc.stdout)

    if "errors" in data:
        raise RuntimeError(f"GitHub GraphQL error: {data['errors']}")

    return data["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def format_number(value: int, lang: str) -> str:
    formatted = f"{value:,}"
    return formatted.replace(",", ".") if lang == "pt" else formatted


def render_svg(login: str, calendar: dict, lang: str) -> str:
    cfg = LOCALE[lang]
    total = int(calendar["totalContributions"])
    weeks = calendar["weeks"]

    width = 960
    height = 250
    cell = 13
    gap = 3
    step = cell + gap  # 16px per column/row
    grid_x = 64
    grid_y = 85

    title_text = cfg["title"].format(total=total)
    if lang == "pt":
        title_text = f"{format_number(total, 'pt')} contribuições no último ano"

    # Month labels: place at the first week where a month starts (avoid crowding)
    raw_months: list[tuple[int, str]] = []
    last_month = None
    for col_idx, week in enumerate(weeks):
        days = week.get("contributionDays", [])
        if not days:
            continue
        first_day = datetime.strptime(days[0]["date"], "%Y-%m-%d")
        month_idx = first_day.month - 1
        x = grid_x + col_idx * step
        if month_idx != last_month:
            raw_months.append((x, cfg["months"][month_idx]))
            last_month = month_idx

    # Drop the very first partial month if the second month starts within 3 columns
    if len(raw_months) >= 2 and (raw_months[1][0] - raw_months[0][0]) < step * 3:
        raw_months.pop(0)
    month_labels = raw_months

    lines: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{title_text}">',
        "  <style>",
        "    .title { font: 400 25px 'Segoe UI', 'Inter', -apple-system, BlinkMacSystemFont, sans-serif; fill: " + PALETTE["title"] + "; }",
        "    .label { font: 400 13px 'Segoe UI', 'Inter', -apple-system, BlinkMacSystemFont, sans-serif; fill: " + PALETTE["label"] + "; }",
        "    .handle { font: 400 14px 'Segoe UI', 'Inter', -apple-system, BlinkMacSystemFont, sans-serif; fill: " + PALETTE["handle"] + "; }",
        "  </style>",
        f'  <rect x="1.5" y="1.5" width="{width - 3}" height="{height - 3}" rx="14" ry="14" fill="{PALETTE["bg"]}" stroke="{PALETTE["border"]}" stroke-width="2"/>',
        f'  <text x="30" y="44" class="title">{title_text}</text>',
    ]

    # Month labels
    for x, label in month_labels:
        lines.append(f'  <text x="{x}" y="75" class="label">{label}</text>')

    # Weekday labels (Mon=1, Wed=3, Fri=5)
    for row_idx, label in cfg["days"].items():
        y = grid_y + row_idx * step + 11
        lines.append(f'  <text x="30" y="{y}" class="label">{label}</text>')

    # Contribution grid
    for col_idx, week in enumerate(weeks):
        x = grid_x + col_idx * step
        for day in week.get("contributionDays", []):
            row_idx = int(day["weekday"])
            y = grid_y + row_idx * step
            level = day.get("contributionLevel", "NONE")
            color = PALETTE["levels"].get(level, PALETTE["levels"]["NONE"])
            date_str = day["date"]
            count = day["contributionCount"]
            lines.append(
                f'  <rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" ry="3" fill="{color}">'
                f"<title>{date_str}: {count}</title></rect>"
            )

    # Footer: handle on the left, legend on the right
    footer_y = 228
    lines.append(f'  <text x="30" y="{footer_y}" class="handle">{login}</text>')

    legend_more_x = 912
    legend_sq_start = legend_more_x - 8 - (len(LEVEL_ORDER) * 16 - 3)
    legend_less_x = legend_sq_start - 8
    lines.append(f'  <text x="{legend_less_x}" y="{footer_y}" text-anchor="end" class="label">{cfg["less"]}</text>')

    for idx, level in enumerate(LEVEL_ORDER):
        sx = legend_sq_start + idx * 16
        sy = footer_y - 11
        color = PALETTE["levels"][level]
        lines.append(f'  <rect x="{sx}" y="{sy}" width="13" height="13" rx="3" ry="3" fill="{color}"/>')

    lines.append(f'  <text x="{legend_more_x}" y="{footer_y}" class="label">{cfg["more"]}</text>')
    lines.append("</svg>")
    return "\n".join(lines) + "\n"


def main() -> None:
    login = os.environ.get("GITHUB_REPOSITORY_OWNER") or "NoctuaCoder"
    calendar = fetch_calendar(login)
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)

    for lang, cfg in LOCALE.items():
        svg = render_svg(login, calendar, lang)
        cfg["output"].write_text(svg, encoding="utf-8")
        print(f"Wrote {cfg['output'].relative_to(ROOT)} ({calendar['totalContributions']} contributions)")


if __name__ == "__main__":
    main()
