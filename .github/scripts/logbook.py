"""Draws Sujal Phapale's daily animated Harbor Logbook SVG on warm cream parchment.

Runs daily inside GitHub Actions with GITHUB_TOKEN (standard library only).
Usage: python3 .github/scripts/logbook.py <github-login> <output.svg>
"""
import datetime as dt
import json
import os
import sys
import urllib.request

QUERY = """
query($login: String!) {
  user(login: $login) {
    repositories(ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false, first: 100,
                 orderBy: {field: STARGAZERS, direction: DESC}) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 8, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name } }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks { contributionDays { contributionCount date } }
      }
    }
  }
}
"""

SKIP_LANGS = {"HTML", "CSS", "SCSS", "Sass", "Less", "Batchfile", "PowerShell", "Dockerfile", "Makefile"}

PAPER   = "#f3ead7"
PAPER2  = "#e8dbc2"
INK     = "#16304a"
BLUE    = "#3c5e7d"
BLUE_LT = "#7d97ad"
RULE    = "#c5b9a2"
RED     = "#c44528"

SERIF = "Georgia, 'Times New Roman', serif"
SANS  = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO  = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def fetch(login):
    token = os.environ.get("GITHUB_TOKEN", "")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json", "User-Agent": "blueprint-logbook"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if data.get("errors") or not data.get("data", {}).get("user"):
        raise RuntimeError(f"GraphQL error: {data.get('errors')}")
    return data["data"]["user"]


def summarize(u):
    repos = u["repositories"]["nodes"]
    stars = sum(r["stargazerCount"] for r in repos)
    langs = {}
    for r in repos:
        for e in r["languages"]["edges"]:
            n = e["node"]["name"]
            if n in SKIP_LANGS:
                continue
            langs[n] = langs.get(n, 0) + e["size"]
    total = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: -kv[1])[:5]
    cc = u["contributionsCollection"]
    days = [d for w in cc["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    days.sort(key=lambda d: d["date"])
    longest = cur = 0
    for d in days:
        cur = cur + 1 if d["contributionCount"] > 0 else 0
        longest = max(longest, cur)
    streak = 0
    for i, d in enumerate(reversed(days)):
        if d["contributionCount"] > 0:
            streak += 1
        elif i == 0:
            continue
        else:
            break
    return {
        "contrib": cc["contributionCalendar"]["totalContributions"],
        "commits": cc["totalCommitContributions"] + cc["restrictedContributionsCount"],
        "prs": cc["totalPullRequestContributions"],
        "repos": u["repositories"]["totalCount"],
        "stars": stars,
        "streak": streak,
        "longest": longest,
        "langs": [(n, sz / total) for n, sz in top],
        "recent": [d["contributionCount"] for d in days[-56:]],
    }


def render(s, updated):
    W, H = 1000, 326
    out = [
        f'<defs><pattern id="lg" width="24" height="24" patternUnits="userSpaceOnUse">'
        f'<path d="M 24 0 L 0 0 0 24" fill="none" stroke="{RULE}" stroke-width="0.55" opacity="0.6"/></pattern></defs>',
        f'<rect width="{W}" height="{H}" rx="3" fill="{PAPER}"/>',
        f'<rect x="16" y="16" width="{W-32}" height="{H-32}" fill="url(#lg)"/>',
        f'<rect x="8" y="8" width="{W-16}" height="{H-16}" fill="none" stroke="{INK}" stroke-width="1.6"/>',
        f'<rect x="16" y="16" width="{W-32}" height="{H-32}" fill="none" stroke="{INK}" stroke-width="0.8"/>',
        f'<line x1="16" y1="42" x2="{W-16}" y2="42" stroke="{INK}" stroke-width="1"/>',
        f'<rect x="16" y="16" width="112" height="26" fill="{INK}"/>',
        f'<text x="72" y="33" class="m" font-size="10.5" font-weight="700" fill="{PAPER}" text-anchor="middle" letter-spacing="1.4">SHEET 10</text>',
        f'<text x="142" y="33" class="m" font-size="11.5" font-weight="700" fill="{INK}" letter-spacing="1.4">HARBOR LOGBOOK  //  LIVE GITHUB TELEMETRY</text>',
        f'<circle cx="848" cy="29.5" r="3" fill="{RED}" class="pulse"/>',
        f'<text x="972" y="33" class="m" font-size="10" font-weight="700" fill="{RED}" text-anchor="end">STAMPED {esc(updated)}</text>',
    ]
    if s is None:
        out.append(f'<text x="500" y="186" class="f" font-size="20" font-weight="700" fill="{INK}" text-anchor="middle">Run the Blueprint GitHub Action once to stamp live metrics</text>')
    else:
        rows = [
            ("01", "CONTRIBUTIONS (LAST YEAR)", str(s["contrib"]), RED),
            ("02", "TOTAL COMMITS",             str(s["commits"]), INK),
            ("03", "CURRENT STREAK (DAYS)",     f'{s["streak"]}d', RED),
            ("04", "LONGEST STREAK (DAYS)",     f'{s["longest"]}d', BLUE),
            ("05", "PUBLIC REPOSITORIES",       str(s["repos"]),   INK),
            ("06", "STARS / PULL REQUESTS",     f'{s["stars"]} / {s["prs"]}', BLUE),
        ]
        for i, (num, k, v, col) in enumerate(rows):
            y = 82 + i * 38
            out.append(
                f'<text x="36" y="{y}" class="m" font-size="10.5" font-weight="700" fill="{BLUE_LT}">{num}</text>'
                f'<text x="66" y="{y}" class="m" font-size="12" font-weight="700" fill="{INK}">{esc(k)}</text>'
                f'<text x="468" y="{y}" class="f" font-size="18" font-weight="700" fill="{col}" text-anchor="end">{esc(v)}</text>'
                f'<line x1="36" y1="{y+11}" x2="468" y2="{y+11}" stroke="{RULE}" stroke-width="0.9"/>'
            )

        out.append(f'<line x1="500" y1="42" x2="500" y2="{H-16}" stroke="{INK}" stroke-width="1"/>')
        out.append(f'<text x="528" y="74" class="m" font-size="10.5" font-weight="800" fill="{RED}" letter-spacing="1.2">LANGUAGE DISTRIBUTION (PUBLIC CODE)</text>')
        for i, (n, frac) in enumerate(s["langs"]):
            y = 92 + i * 28
            w = max(5, int(250 * frac))
            bar_col = RED if i == 0 else (INK if i % 2 == 1 else BLUE)
            out.append(
                f'<text x="528" y="{y+10}" class="m" font-size="11" font-weight="700" fill="{INK}">{esc(n.upper()[:13])}</text>'
                f'<rect x="650" y="{y}" width="250" height="11" fill="{PAPER2}" stroke="{INK}" stroke-width="0.7"/>'
                f'<rect x="650" y="{y}" width="0" height="11" fill="{bar_col}">'
                f'<animate attributeName="width" from="0" to="{w}" dur="1.1s" begin="{0.15+i*0.14:.2f}s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="0.22 1 0.36 1"/></rect>'
                f'<text x="964" y="{y+10}" class="m" font-size="10.5" font-weight="700" fill="{BLUE}" text-anchor="end">{frac*100:.0f}%</text>'
            )

        out.append(f'<text x="528" y="246" class="m" font-size="10" font-weight="800" fill="{INK}" letter-spacing="1.2">8-WEEK TIDE RECORD</text>')
        rec = s["recent"]
        mx = max(rec + [1])
        palette = [PAPER2, "#b8c7d4", "#6b8ba6", BLUE, RED]
        for i, v in enumerate(rec):
            col, row = i // 7, i % 7
            lvl = 0 if v == 0 else 1 + min(3, int(3 * v / mx))
            out.append(f'<rect x="{528 + col*22}" y="{256 + row*6}" width="18" height="4" fill="{palette[lvl]}"/>')

    style = ".pulse{animation:pl 2.4s ease-in-out infinite}@keyframes pl{0%,100%{opacity:1}50%{opacity:.2}}"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Harbor Logbook live GitHub telemetry">'
        f'<title>Harbor Logbook live GitHub telemetry</title>'
        f'<defs><style>.f{{font-family:{SERIF};}}.s{{font-family:{SANS};}}.m{{font-family:{MONO};}}{style}</style></defs>'
        + "".join(out)
        + "</svg>\n"
    )


def main():
    login, out_path = sys.argv[1], sys.argv[2]
    updated = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    try:
        s = summarize(fetch(login))
    except Exception as e:
        print(f"logbook: falling back ({e})", file=sys.stderr)
        s = None
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(render(s, updated))
    print("Wrote", out_path)


if __name__ == "__main__":
    main()
