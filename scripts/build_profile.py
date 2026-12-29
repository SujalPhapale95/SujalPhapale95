import argparse
import json
import os
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

# Edit any flat studio colors here and re-run `python scripts/build_profile.py --assets`
PALETTE = {
    "bg": "#151821",       # Deep Studio Slate
    "panel": "#1E222E",    # Viewport Panel
    "inset": "#0F1118",    # Dark Canvas Inset
    "border": "#32384A",   # UI Hairline
    "text": "#F5F2EB",     # Warm Paper White
    "muted": "#969EB3",    # Cool Studio Grey
    "orange": "#FF7A1A",   # Blender Orange (3D & Hero)
    "teal": "#2EC4B6",     # Node Teal (AI / ML / RAG)
    "sky": "#38A3F1",      # Backend Sky (FastAPI / PyTorch)
    "gold": "#F4B942",     # Keyframe Gold (SaaS / Certs)
    "coral": "#F25F5C",    # Rec Red (Security / Shorts)
}

MONO = "ui-monospace, 'Cascadia Code', 'JetBrains Mono', SFMono-Regular, Menlo, Consolas, monospace"
SANS = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"


def svg(w: int, h: int, body: str, label: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="{w}" height="{h}" role="img" aria-label="{escape(label)}">\n'
        f"  <style>\n"
        f"    .m {{ font-family: {MONO}; }}\n"
        f"    .s {{ font-family: {SANS}; }}\n"
        f"    .blink {{ animation: blink 1.4s step-end infinite; }}\n"
        f"    .pulse {{ animation: pulse 2.2s ease-in-out infinite; }}\n"
        f"    @keyframes blink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.15; }} }}\n"
        f"    @keyframes pulse {{ 0%, 100% {{ opacity: 0.9; }} 50% {{ opacity: 0.25; }} }}\n"
        f"  </style>\n"
        f"{body}\n"
        f"</svg>\n"
    )


def make_hero() -> str:
    c = PALETTE
    body = f"""
  <defs>
    <clipPath id="shadedPass">
      <rect x="548" y="48" width="144" height="184">
        <animate attributeName="width"
                 values="22;266;266;22;22"
                 keyTimes="0;0.42;0.54;0.92;1"
                 dur="7.5s"
                 calcMode="spline"
                 keySplines="0.45 0 0.25 1; 0 0 1 1; 0.45 0 0.25 1; 0 0 1 1"
                 repeatCount="indefinite" />
      </rect>
    </clipPath>
    <pattern id="vpDots" width="20" height="20" patternUnits="userSpaceOnUse">
      <circle cx="10" cy="10" r="0.85" fill="#2A3040" />
    </pattern>
  </defs>

  <rect x="1" y="1" width="858" height="246" rx="8" fill="{c["bg"]}" stroke="{c["border"]}" stroke-width="1.5" />

  <path d="M 1 9 Q 1 1 9 1 L 851 1 Q 859 1 859 9 L 859 34 L 1 34 Z" fill="{c["panel"]}" />
  <line x1="1" y1="34" x2="859" y2="34" stroke="{c["border"]}" stroke-width="1" />

  <rect x="16" y="13" width="8" height="8" rx="1.5" fill="{c["orange"]}" />
  <rect x="28" y="13" width="8" height="8" rx="1.5" fill="{c["teal"]}" />
  <rect x="40" y="13" width="8" height="8" rx="1.5" fill="{c["sky"]}" />
  <rect x="52" y="13" width="8" height="8" rx="1.5" fill="{c["gold"]}" />
  <rect x="72" y="8" width="160" height="19" rx="3" fill="{c["inset"]}" stroke="{c["border"]}" stroke-width="1" />
  <text x="152" y="21" text-anchor="middle" fill="{c["orange"]}" font-size="10" font-weight="700" class="m">sujal_phapale.blend</text>
  <text x="248" y="21" fill="{c["muted"]}" font-size="10" class="m">Layout  ·  Shading  ·  AI Pipeline</text>
  <text x="842" y="21" text-anchor="end" fill="{c["muted"]}" font-size="10" class="m">CUDA · RTX 3060 Ti · 60 FPS</text>

  <text x="24" y="64" fill="{c["teal"]}" font-size="11" font-weight="700" letter-spacing="1.4" class="m">SCENE 01 // AI ENGINEER  +  3D ARTIST</text>
  <text x="22" y="114" fill="{c["text"]}" font-size="44" font-weight="800" letter-spacing="-1" class="s">SUJAL PHAPALE<tspan fill="{c["orange"]}">.</tspan></text>
  <text x="24" y="142" fill="{c["muted"]}" font-size="13.5" class="s">Python, PyTorch &amp; FastAPI backends — plus Blender 3D worlds &amp; shorts.</text>

  <rect x="24" y="162" width="134" height="28" rx="4" fill="{c["panel"]}" stroke="{c["sky"]}" stroke-width="1.4" />
  <text x="91" y="180" text-anchor="middle" fill="{c["sky"]}" font-size="10.5" font-weight="700" class="m">B.TECH CS '26</text>

  <rect x="168" y="162" width="144" height="28" rx="4" fill="{c["panel"]}" stroke="{c["gold"]}" stroke-width="1.4" />
  <text x="240" y="180" text-anchor="middle" fill="{c["gold"]}" font-size="10.5" font-weight="700" class="m">NAVI MUMBAI, IN</text>

  <rect x="322" y="162" width="198" height="28" rx="4" fill="{c["teal"]}" />
  <text x="421" y="180" text-anchor="middle" fill="{c["inset"]}" font-size="10.5" font-weight="800" class="m">OPEN TO SWE / AI ROLES</text>

  <line x1="24" y1="218" x2="520" y2="218" stroke="{c["border"]}" stroke-width="2" />
  <polygon points="118,218 124,212 130,218 124,224" fill="{c["sky"]}" />
  <polygon points="244,218 250,212 256,218 250,224" fill="{c["coral"]}" />
  <polygon points="368,218 374,212 380,218 374,224" fill="{c["gold"]}" />
  <polygon points="486,218 492,212 498,218 492,224" fill="{c["teal"]}" />
  <line x1="24" y1="206" x2="24" y2="230" stroke="{c["orange"]}" stroke-width="2">
    <animate attributeName="x1" values="24;516;24" dur="10s" repeatCount="indefinite" />
    <animate attributeName="x2" values="24;516;24" dur="10s" repeatCount="indefinite" />
  </line>

  <rect x="548" y="48" width="290" height="184" rx="5" fill="{c["inset"]}" stroke="{c["border"]}" stroke-width="1.5" />
  <rect x="549" y="49" width="288" height="182" rx="4" fill="url(#vpDots)" />

  <g fill="none" stroke-width="1.15" stroke-linejoin="round">
    <g stroke="#59627A">
      <polygon points="693,128 757,160 693,192 629,160" />
      <polyline points="629,160 629,176 693,208 757,176 757,160" />
      <line x1="693" y1="192" x2="693" y2="208" />
    </g>
    <g stroke="{c["sky"]}">
      <polygon points="693,74 725,90 693,106 661,90" />
      <polyline points="661,90 661,144 693,160 725,144 725,90" />
      <line x1="693" y1="106" x2="693" y2="160" />
    </g>
    <g stroke="{c["gold"]}">
      <polygon points="725,112 757,128 725,144 693,128" />
      <polyline points="693,128 693,160 725,176 757,160 757,128" />
      <line x1="725" y1="144" x2="725" y2="176" />
    </g>
    <g stroke="{c["teal"]}">
      <polygon points="661,122 693,138 661,154 629,138" />
      <polyline points="629,138 629,160 661,176 693,160 693,138" />
      <line x1="661" y1="154" x2="661" y2="176" />
    </g>
    <g stroke="{c["orange"]}" stroke-width="1.3">
      <polygon points="693,148 713,158 693,168 673,158" />
      <polyline points="673,158 673,178 693,188 713,178 713,158" />
      <line x1="693" y1="168" x2="693" y2="188" />
    </g>
  </g>

  <g clip-path="url(#shadedPass)" stroke="{c["inset"]}" stroke-width="1" stroke-linejoin="round">
    <polygon points="693,128 757,160 693,192 629,160" fill="#E8E4DA" />
    <polygon points="629,160 693,192 693,208 629,176" fill="#A9A59B" />
    <polygon points="757,160 693,192 693,208 757,176" fill="#63605A" />

    <polygon points="693,74 725,90 693,106 661,90" fill="#6EC1FF" />
    <polygon points="661,90 693,106 693,160 661,144" fill="{c["sky"]}" />
    <polygon points="725,90 693,106 693,160 725,144" fill="#1D67A3" />

    <polygon points="725,112 757,128 725,144 693,128" fill="#FFD36B" />
    <polygon points="693,128 725,144 725,176 693,160" fill="{c["gold"]}" />
    <polygon points="757,128 725,144 725,176 757,160" fill="#AD7D16" />

    <polygon points="661,122 693,138 661,154 629,138" fill="#6BE6D9" />
    <polygon points="629,138 661,154 661,176 629,160" fill="{c["teal"]}" />
    <polygon points="693,138 661,154 661,176 693,160" fill="#18786F" />

    <polygon points="693,148 713,158 693,168 673,158" fill="#FFA159" />
    <polygon points="673,158 693,168 693,188 673,178" fill="{c["orange"]}" />
    <polygon points="713,158 693,168 693,188 713,178" fill="#A64805" />
  </g>

  <line x1="692" y1="48" x2="692" y2="232" stroke="{c["text"]}" stroke-width="1.4">
    <animate attributeName="x1"
             values="570;814;814;570;570"
             keyTimes="0;0.42;0.54;0.92;1"
             dur="7.5s"
             calcMode="spline"
             keySplines="0.45 0 0.25 1; 0 0 1 1; 0.45 0 0.25 1; 0 0 1 1"
             repeatCount="indefinite" />
    <animate attributeName="x2"
             values="570;814;814;570;570"
             keyTimes="0;0.42;0.54;0.92;1"
             dur="7.5s"
             calcMode="spline"
             keySplines="0.45 0 0.25 1; 0 0 1 1; 0.45 0 0.25 1; 0 0 1 1"
             repeatCount="indefinite" />
  </line>

  <text x="560" y="65" fill="{c["teal"]}" font-size="9" font-weight="700" class="m">SHADED</text>
  <circle cx="793" cy="61.5" r="3.2" fill="{c["coral"]}" class="blink" />
  <text x="826" y="65" text-anchor="end" fill="{c["coral"]}" font-size="9" font-weight="700" class="m">REC</text>
  <text x="560" y="221" fill="{c["muted"]}" font-size="9" class="m">VIEW // ORTHO</text>
  <text x="826" y="221" text-anchor="end" fill="{c["muted"]}" font-size="9" class="m">WIREFRAME</text>
"""
    return svg(860, 248, body, "Sujal Phapale - Blender Viewport and AI Engineer Hero")


def make_intro() -> str:
    c = PALETTE
    body = f"""
  <rect x="1" y="1" width="858" height="104" rx="8" fill="{c["panel"]}" stroke="{c["border"]}" stroke-width="1.5" />
  <rect x="1" y="1" width="6" height="104" rx="3" fill="{c["orange"]}" />

  <rect x="22" y="18" width="68" height="68" rx="6" fill="{c["inset"]}" stroke="{c["orange"]}" stroke-width="1.5" />
  <polygon points="56,30 76,41 56,52 36,41" fill="{c["teal"]}" />
  <polygon points="36,41 56,52 56,72 36,61" fill="{c["orange"]}" />
  <polygon points="76,41 56,52 56,72 76,61" fill="{c["sky"]}" />

  <text x="108" y="37" fill="{c["gold"]}" font-size="11" font-weight="700" letter-spacing="1.2" class="m">DIRECTOR'S NOTE // CODE + 3D CRAFT</text>
  <text x="108" y="62" fill="{c["text"]}" font-size="14" class="s">Computer Engineering graduate (RAIT '26) building AI/ML pipelines, RAG chatbots,</text>
  <text x="108" y="83" fill="{c["text"]}" font-size="14" class="s">FastAPI backends, and local PyTorch models — alongside freelance Blender 3D &amp; shorts.</text>
"""
    return svg(860, 106, body, "Director note intro card for Sujal Phapale")


def make_button(label: str, sub: str, accent: str) -> str:
    c = PALETTE
    body = f"""
  <rect x="1" y="1" width="268" height="58" rx="6" fill="{c["panel"]}" stroke="{c["border"]}" stroke-width="1.5" />
  <rect x="1" y="1" width="8" height="58" rx="3" fill="{accent}" />
  <text x="24" y="26" fill="{c["text"]}" font-size="13.5" font-weight="800" letter-spacing="0.8" class="m">{escape(label)}</text>
  <text x="24" y="45" fill="{accent}" font-size="10.5" font-weight="700" class="m">{escape(sub)}</text>
  <text x="252" y="35" text-anchor="end" fill="{accent}" font-size="15" font-weight="700" class="m">↗</text>
"""
    return svg(270, 60, body, f"{label} - {sub}")


def make_banner(code: str, title: str, tag: str, accent: str) -> str:
    c = PALETTE
    body = f"""
  <rect x="1" y="3" width="858" height="44" rx="5" fill="{c["panel"]}" stroke="{c["border"]}" stroke-width="1.5" />
  <rect x="1" y="3" width="118" height="44" rx="4" fill="{accent}" />
  <text x="60" y="30" text-anchor="middle" fill="{c["inset"]}" font-size="11.5" font-weight="800" letter-spacing="1" class="m">{escape(code)}</text>
  <text x="138" y="30" fill="{c["text"]}" font-size="15.5" font-weight="800" letter-spacing="1" class="m">{escape(title)}</text>
  <text x="842" y="29" text-anchor="end" fill="{accent}" font-size="10.5" font-weight="700" letter-spacing="1" class="m">{escape(tag)}</text>
"""
    return svg(860, 50, body, f"{code}: {title}")


def make_timeline() -> str:
    c = PALETTE
    frames = [
        (92,  "2022–26", "RAIT, NAVI MUMBAI", "B.Tech CS",       c["sky"],    False),
        (262, "2024–25", "THE WALL",          "Jr. Design Head", c["coral"],  False),
        (432, "2026",    "TATA × HONEYCOMB",  "ITMS Survey",     c["gold"],   False),
        (602, "ACTIVE",  "BLENDER 3D",        "Solo Freelance",  c["orange"], False),
        (772, "NOW",     "NEXT ROLE",         "SWE / AI Eng",    c["teal"],   True),
    ]
    ticks = "".join(
        f'  <line x1="{x}" y1="32" x2="{x}" y2="{44 if x % 85 == 0 else 39}" stroke="{c["border"]}" stroke-width="1" />\n'
        for x in range(30, 840, 17)
    )
    items = []
    for x, yr, title, sub, col, active in frames:
        if active:
            items.append(
                f'  <rect x="{x-42}" y="48" width="84" height="20" rx="3" fill="{col}" />'
                f'  <text x="{x}" y="62" text-anchor="middle" fill="{c["inset"]}" font-size="9.5" font-weight="800" class="m">▶ KEYFRAME</text>'
                f'  <polygon points="{x},118 {x+20},98 {x},78 {x-20},98" fill="none" stroke="{col}" stroke-width="2" class="pulse" />'
            )
        else:
            items.append(
                f'  <text x="{x}" y="64" text-anchor="middle" fill="{c["muted"]}" font-size="10" font-weight="700" class="m">{escape(yr)}</text>'
            )
        items.append(
            f'  <polygon points="{x},111 {x+13},98 {x},85 {x-13},98" fill="{col}" stroke="{c["inset"]}" stroke-width="2" />'
            f'  <line x1="{x}" y1="115" x2="{x}" y2="140" stroke="{c["border"]}" stroke-width="1" stroke-dasharray="3 3" />'
            f'  <text x="{x}" y="158" text-anchor="middle" fill="{col}" font-size="11.5" font-weight="800" class="m">{escape(title)}</text>'
            f'  <text x="{x}" y="176" text-anchor="middle" fill="{c["text"]}" font-size="11.5" class="s">{escape(sub)}</text>'
        )

    body = f"""
  <rect x="1" y="1" width="858" height="202" rx="8" fill="{c["bg"]}" stroke="{c["border"]}" stroke-width="1.5" />
  <path d="M 1 9 Q 1 1 9 1 L 851 1 Q 859 1 859 9 L 859 32 L 1 32 Z" fill="{c["panel"]}" />
  <line x1="1" y1="32" x2="859" y2="32" stroke="{c["border"]}" stroke-width="1" />
  <text x="18" y="20" fill="{c["muted"]}" font-size="10" font-weight="700" letter-spacing="1" class="m">DOPESHEET // CAREER KEYFRAMES</text>
  <text x="842" y="20" text-anchor="end" fill="{c["gold"]}" font-size="10" class="m">FRAMES: 001 → 2026</text>
{ticks}
  <line x1="92" y1="98" x2="772" y2="98" stroke="{c["border"]}" stroke-width="3" />
{chr(10).join(items)}
"""
    return svg(860, 204, body, "Blender Dope Sheet Career Keyframe Timeline")


def make_nodes() -> str:
    c = PALETTE
    meters = [
        ("AI / ML", 9, c["teal"]),
        ("BACKEND", 8, c["sky"]),
        ("BLENDER", 9, c["orange"]),
        ("NETWORK", 7, c["gold"]),
    ]
    meter_svg = []
    for i, (name, lvl, col) in enumerate(meters):
        y = 92 + i * 32
        meter_svg.append(
            f'  <text x="634" y="{y}" fill="{c["text"]}" font-size="10.5" font-weight="700" class="m">{name}</text>'
            f'  <text x="822" y="{y}" text-anchor="end" fill="{col}" font-size="10.5" font-weight="700" class="m">{lvl}/10</text>'
            f'  <rect x="634" y="{y+6}" width="188" height="7" rx="2" fill="{c["inset"]}" />'
            f'  <rect x="634" y="{y+6}" width="{int(188 * lvl / 10)}" height="7" rx="2" fill="{col}" />'
        )

    body = f"""
  <rect x="1" y="1" width="858" height="252" rx="8" fill="{c["inset"]}" stroke="{c["border"]}" stroke-width="1.5" />

  <path d="M 244 52 C 282 52, 274 90, 312 90" fill="none" stroke="{c["teal"]}" stroke-width="2.2" />
  <path d="M 244 128 C 278 128, 278 128, 312 128" fill="none" stroke="{c["sky"]}" stroke-width="2.2" />
  <path d="M 244 204 C 282 204, 274 166, 312 166" fill="none" stroke="{c["orange"]}" stroke-width="2.2" />
  <path d="M 550 128 C 584 128, 584 128, 618 128" fill="none" stroke="{c["gold"]}" stroke-width="2.5" />

  <rect x="20" y="18" width="224" height="66" rx="6" fill="{c["panel"]}" stroke="{c["border"]}" stroke-width="1.5" />
  <path d="M 20 24 Q 20 18 26 18 L 238 18 Q 244 18 244 24 L 244 40 L 20 40 Z" fill="{c["teal"]}" />
  <text x="32" y="33" fill="{c["inset"]}" font-size="10" font-weight="800" class="m">INPUT // AI &amp; ML</text>
  <text x="32" y="59" fill="{c["text"]}" font-size="11.5" class="m">PyTorch · TensorFlow</text>
  <text x="32" y="75" fill="{c["muted"]}" font-size="10.5" class="m">LangChain · ChromaDB · HF</text>
  <circle cx="244" cy="52" r="4.5" fill="{c["teal"]}" stroke="{c["inset"]}" stroke-width="1.5" />

  <rect x="20" y="94" width="224" height="66" rx="6" fill="{c["panel"]}" stroke="{c["border"]}" stroke-width="1.5" />
  <path d="M 20 100 Q 20 94 26 94 L 238 94 Q 244 94 244 100 L 244 116 L 20 116 Z" fill="{c["sky"]}" />
  <text x="32" y="109" fill="{c["inset"]}" font-size="10" font-weight="800" class="m">INPUT // BACKEND</text>
  <text x="32" y="135" fill="{c["text"]}" font-size="11.5" class="m">Python · FastAPI · SQL</text>
  <text x="32" y="151" fill="{c["muted"]}" font-size="10.5" class="m">REST APIs · Next.js · uv</text>
  <circle cx="244" cy="128" r="4.5" fill="{c["sky"]}" stroke="{c["inset"]}" stroke-width="1.5" />

  <rect x="20" y="170" width="224" height="66" rx="6" fill="{c["panel"]}" stroke="{c["border"]}" stroke-width="1.5" />
  <path d="M 20 176 Q 20 170 26 170 L 238 170 Q 244 170 244 176 L 244 192 L 20 192 Z" fill="{c["orange"]}" />
  <text x="32" y="185" fill="{c["inset"]}" font-size="10" font-weight="800" class="m">INPUT // 3D &amp; MOTION</text>
  <text x="32" y="211" fill="{c["text"]}" font-size="11.5" class="m">Blender · Three.js</text>
  <text x="32" y="227" fill="{c["muted"]}" font-size="10.5" class="m">Rigs · Remotion · ASCII</text>
  <circle cx="244" cy="204" r="4.5" fill="{c["orange"]}" stroke="{c["inset"]}" stroke-width="1.5" />

  <rect x="312" y="34" width="238" height="188" rx="6" fill="{c["panel"]}" stroke="{c["border"]}" stroke-width="1.5" />
  <path d="M 312 40 Q 312 34 318 34 L 544 34 Q 550 34 550 40 L 550 60 L 312 60 Z" fill="{c["coral"]}" />
  <text x="326" y="51" fill="{c["inset"]}" font-size="10.5" font-weight="800" class="m">MIX SHADER // BUILDER</text>

  <text x="328" y="88" fill="{c["muted"]}" font-size="10.5" class="m">RIG  <tspan fill="{c["text"]}">RTX 3060 Ti · CUDA</tspan></text>
  <text x="328" y="114" fill="{c["muted"]}" font-size="10.5" class="m">ENV  <tspan fill="{c["teal"]}">Python · uv · Docker</tspan></text>
  <text x="328" y="140" fill="{c["muted"]}" font-size="10.5" class="m">NET  <tspan fill="{c["sky"]}">Cisco · AWS Cloud</tspan></text>
  <text x="328" y="166" fill="{c["muted"]}" font-size="10.5" class="m">ART  <tspan fill="{c["orange"]}">3D Worlds · Shorts</tspan></text>
  <text x="328" y="198" fill="{c["gold"]}" font-size="10.5" font-weight="700" class="m">MODE: MULTI-PROVIDER AI</text>

  <circle cx="312" cy="90" r="4.5" fill="{c["teal"]}" stroke="{c["inset"]}" stroke-width="1.5" />
  <circle cx="312" cy="128" r="4.5" fill="{c["sky"]}" stroke="{c["inset"]}" stroke-width="1.5" />
  <circle cx="312" cy="166" r="4.5" fill="{c["orange"]}" stroke="{c["inset"]}" stroke-width="1.5" />
  <circle cx="550" cy="128" r="4.5" fill="{c["gold"]}" stroke="{c["inset"]}" stroke-width="1.5" />

  <rect x="618" y="34" width="220" height="188" rx="6" fill="{c["panel"]}" stroke="{c["border"]}" stroke-width="1.5" />
  <path d="M 618 40 Q 618 34 624 34 L 832 34 Q 838 34 838 40 L 838 60 L 618 60 Z" fill="{c["gold"]}" />
  <text x="632" y="51" fill="{c["inset"]}" font-size="10.5" font-weight="800" class="m">OUTPUT // LEVELS</text>
  <circle cx="618" cy="128" r="4.5" fill="{c["gold"]}" stroke="{c["inset"]}" stroke-width="1.5" />
{chr(10).join(meter_svg)}
"""
    return svg(860, 254, body, "Shader Node Graph of Sujal Phapale skills")


def make_build_card(tag: str, title: str, sub: str, status: str, accent: str) -> str:
    c = PALETTE
    body = f"""
  <rect x="1" y="1" width="858" height="80" rx="6" fill="{c["panel"]}" stroke="{accent}" stroke-width="1.6" />
  <rect x="1" y="1" width="10" height="80" rx="3" fill="{accent}" />
  <text x="26" y="24" fill="{accent}" font-size="10.5" font-weight="800" letter-spacing="1.2" class="m">{escape(tag)}</text>
  <text x="26" y="48" fill="{c["text"]}" font-size="19.5" font-weight="800" class="s">{escape(title)}</text>
  <text x="26" y="68" fill="{c["muted"]}" font-size="12" class="s">{escape(sub)}</text>
  <rect x="712" y="25" width="126" height="30" rx="4" fill="{accent}" />
  <text x="775" y="44" text-anchor="middle" fill="{c["inset"]}" font-size="11" font-weight="800" letter-spacing="1" class="m">{escape(status)}</text>
"""
    return svg(860, 82, body, f"{tag} - {title}")


def make_shelf() -> str:
    c = PALETTE
    rows = [
        (c["teal"],   ["Python", "PyTorch", "TensorFlow", "LangChain", "ChromaDB", "Hugging Face"]),
        (c["sky"],    ["FastAPI", "SQL", "REST APIs", "JavaScript", "NumPy/Pandas", "uv"]),
        (c["orange"], ["Blender 3D", "Three.js", "Remotion", "Rigging", "ASCII Art", "Figma"]),
        (c["gold"],   ["GitHub CI", "Docker", "AWS Cloud", "Cisco Net", "pytest/Ruff", "VS Code"]),
    ]
    tiles = []
    for r_i, (col, items) in enumerate(rows):
        y = 18 + r_i * 48
        for c_i, name in enumerate(items):
            x = 18 + c_i * 138
            tiles.append(
                f'  <rect x="{x}" y="{y}" width="130" height="38" rx="4" fill="{c["panel"]}" stroke="{c["border"]}" stroke-width="1.3" />'
                f'  <rect x="{x}" y="{y}" width="5" height="38" rx="2" fill="{col}" />'
                f'  <text x="{x+69}" y="{y+23}" text-anchor="middle" fill="{c["text"]}" font-size="11.5" font-weight="700" class="m">{escape(name)}</text>'
            )
    body = f"""
  <rect x="1" y="1" width="858" height="218" rx="8" fill="{c["bg"]}" stroke="{c["border"]}" stroke-width="1.5" />
{chr(10).join(tiles)}
"""
    return svg(860, 220, body, "Asset shelf of active tools and technologies")


def make_badges() -> str:
    c = PALETTE
    items = [
        ("AWS CLOUD", "Cloud Architecting", c["gold"]),
        ("CISCO CYBER", "Intro to Cybersecurity", c["sky"]),
        ("ALTERYX ML", "ML Fundamentals", c["teal"]),
        ("SAFESURF", "TensorFlow + WHOIS", c["coral"]),
        ("CUDA LLMs", "Built From Scratch", c["teal"]),
        ("BLENDER 3D", "Freelance 3D Artist", c["orange"]),
        ("THE WALL", "Jr. Designer Head", c["coral"]),
        ("ITMS STUDY", "Tata × Honeycomb", c["gold"]),
    ]
    cards = []
    for i, (title, sub, col) in enumerate(items):
        col_i = i % 4
        row_i = i // 4
        x = 18 + col_i * 207
        y = 18 + row_i * 84
        cards.append(
            f'  <rect x="{x}" y="{y}" width="197" height="72" rx="6" fill="{c["panel"]}" stroke="{c["border"]}" stroke-width="1.4" />'
            f'  <rect x="{x+10}" y="{y+16}" width="36" height="40" rx="4" fill="{c["inset"]}" stroke="{col}" stroke-width="1.5" />'
            f'  <polygon points="{x+28},{y+24} {x+36},{y+36} {x+28},{y+48} {x+20},{y+36}" fill="{col}" />'
            f'  <text x="{x+56}" y="{y+33}" fill="{col}" font-size="10.5" font-weight="800" class="m">{escape(title)}</text>'
            f'  <text x="{x+56}" y="{y+51}" fill="{c["muted"]}" font-size="10.5" class="s">{escape(sub)}</text>'
        )
    body = f"""
  <rect x="1" y="1" width="858" height="192" rx="8" fill="{c["bg"]}" stroke="{c["border"]}" stroke-width="1.5" />
{chr(10).join(cards)}
"""
    return svg(860, 194, body, "Verified certifications and career milestones")


def make_pipeline() -> str:
    c = PALETTE
    steps = [
        ("01 // AUDIT", "Verify scripts & deps", c["coral"]),
        ("02 // CORE", "Build the layer below", c["teal"]),
        ("03 // OPEN", "No vendor lock-in", c["sky"]),
        ("04 // CRAFT", "Polish UI & visuals", c["orange"]),
    ]
    blocks = []
    for i, (head, desc, col) in enumerate(steps):
        x = 18 + i * 210
        blocks.append(
            f'  <rect x="{x}" y="18" width="192" height="68" rx="6" fill="{c["panel"]}" stroke="{col}" stroke-width="1.5" />'
            f'  <text x="{x+16}" y="42" fill="{col}" font-size="11.5" font-weight="800" class="m">{escape(head)}</text>'
            f'  <text x="{x+16}" y="66" fill="{c["text"]}" font-size="12" class="s">{escape(desc)}</text>'
        )
        if i < 3:
            blocks.append(f'  <text x="{x+201}" y="57" text-anchor="middle" fill="{c["muted"]}" font-size="14" class="m">→</text>')
    body = f"""
  <rect x="1" y="1" width="858" height="102" rx="8" fill="{c["bg"]}" stroke="{c["border"]}" stroke-width="1.5" />
{chr(10).join(blocks)}
"""
    return svg(860, 104, body, "Studio engineering workflow pipeline")


def fetch_github_stats() -> dict:
    username = os.environ.get("GITHUB_REPOSITORY_OWNER")
    token = os.environ.get("GITHUB_TOKEN")
    if not username or not token:
        return {"contributions": "—", "repos": "—", "stars": "—", "langs": "Python · TypeScript · SQL"}

    query = """
    query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          contributionCalendar { totalContributions }
        }
        repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
          totalCount
          nodes {
            stargazerCount
            languages(first: 5, orderBy: {field: SIZE, direction: DESC}) {
              edges { size node { name } }
            }
          }
        }
      }
    }
    """
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": {"login": username}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode())["data"]["user"]

    repos = data["repositories"]["nodes"]
    stars = sum(r["stargazerCount"] for r in repos)
    lang_totals: dict[str, int] = {}
    for r in repos:
        for edge in r["languages"]["edges"]:
            name = edge["node"]["name"]
            lang_totals[name] = lang_totals.get(name, 0) + edge["size"]
    top_langs = sorted(lang_totals, key=lang_totals.get, reverse=True)[:3] or ["Python"]

    return {
        "contributions": str(data["contributionsCollection"]["contributionCalendar"]["totalContributions"]),
        "repos": str(data["repositories"]["totalCount"]),
        "stars": str(stars),
        "langs": " · ".join(top_langs),
    }


def make_scoreboard(stats: dict) -> str:
    c = PALETTE
    body = f"""
  <rect x="1" y="1" width="858" height="122" rx="8" fill="{c["bg"]}" stroke="{c["border"]}" stroke-width="1.5" />
  <text x="22" y="26" fill="{c["teal"]}" font-size="11" font-weight="800" letter-spacing="1.4" class="m">RENDER LOG // LIVE GITHUB TELEMETRY</text>
  <text x="838" y="26" text-anchor="end" fill="{c["muted"]}" font-size="10" class="m">AUTO-SYNCED DAILY</text>
  <line x1="20" y1="36" x2="840" y2="36" stroke="{c["border"]}" stroke-width="1" />

  <rect x="22" y="48" width="182" height="58" rx="5" fill="{c["panel"]}" stroke="{c["teal"]}" stroke-width="1.4" />
  <text x="36" y="68" fill="{c["muted"]}" font-size="9.5" class="m">CONTRIBUTIONS (1Y)</text>
  <text x="36" y="94" fill="{c["teal"]}" font-size="22" font-weight="800" class="m">{escape(stats["contributions"])}</text>

  <rect x="218" y="48" width="160" height="58" rx="5" fill="{c["panel"]}" stroke="{c["sky"]}" stroke-width="1.4" />
  <text x="232" y="68" fill="{c["muted"]}" font-size="9.5" class="m">PUBLIC REPOS</text>
  <text x="232" y="94" fill="{c["sky"]}" font-size="22" font-weight="800" class="m">{escape(stats["repos"])}</text>

  <rect x="392" y="48" width="148" height="58" rx="5" fill="{c["panel"]}" stroke="{c["gold"]}" stroke-width="1.4" />
  <text x="406" y="68" fill="{c["muted"]}" font-size="9.5" class="m">TOTAL STARS</text>
  <text x="406" y="94" fill="{c["gold"]}" font-size="22" font-weight="800" class="m">{escape(stats["stars"])}</text>

  <rect x="554" y="48" width="284" height="58" rx="5" fill="{c["panel"]}" stroke="{c["orange"]}" stroke-width="1.4" />
  <text x="568" y="68" fill="{c["muted"]}" font-size="9.5" class="m">TOP LANGUAGES</text>
  <text x="568" y="92" fill="{c["orange"]}" font-size="14" font-weight="800" class="m">{escape(stats["langs"])}</text>
"""
    return svg(860, 124, body, "Live GitHub telemetry scoreboard")


def make_footer_cta() -> str:
    c = PALETTE
    body = f"""
  <rect x="1" y="1" width="858" height="90" rx="8" fill="{c["panel"]}" stroke="{c["orange"]}" stroke-width="1.8" />
  <text x="430" y="39" text-anchor="middle" fill="{c["orange"]}" font-size="18" font-weight="800" letter-spacing="2" class="m">RENDER COMPLETE  //  LET'S BUILD</text>
  <text x="430" y="66" text-anchor="middle" fill="{c["text"]}" font-size="12" class="m">CLICK TO CONNECT ON LINKEDIN  ·  OPEN TO SWE, AI ENGINEER &amp; 3D COLLABS</text>
"""
    return svg(860, 92, body, "Render complete - click to connect on LinkedIn")


def build_static_assets(out_dir: Path) -> dict[str, str]:
    out_dir.mkdir(parents=True, exist_ok=True)
    files = {
        "hero.svg": make_hero(),
        "intro.svg": make_intro(),
        "btn-linkedin.svg": make_button("LINKEDIN", "CONNECT · HIRE", PALETTE["sky"]),
        "btn-instagram.svg": make_button("INSTAGRAM", "3D ART · SHORTS", PALETTE["orange"]),
        "btn-repos.svg": make_button("REPOSITORIES", "ALL PUBLIC CODE", PALETTE["teal"]),
        "banner-timeline.svg": make_banner("01 / DOPE", "CAREER TIMELINE", "2022 → 2026", PALETTE["sky"]),
        "banner-nodes.svg": make_banner("02 / NODE", "SKILL GRAPH", "SHADER & STACK", PALETTE["teal"]),
        "banner-builds.svg": make_banner("03 / MAIN", "FLAGSHIP BUILDS", "AI · BACKEND · SAAS", PALETTE["coral"]),
        "banner-creative.svg": make_banner("04 / 3D", "3D & CREATIVE LAB", "BLENDER · MOTION · ASCII", PALETTE["orange"]),
        "banner-shelf.svg": make_banner("05 / TOOL", "ASSET SHELF", "ACTIVE STACK", PALETTE["gold"]),
        "banner-badges.svg": make_banner("06 / CERT", "CREDENTIALS & MILESTONES", "VERIFIED", PALETTE["gold"]),
        "banner-pipeline.svg": make_banner("07 / FLOW", "HOW I WORK", "STUDIO PIPELINE", PALETTE["sky"]),
        "banner-stats.svg": make_banner("08 / LIVE", "RENDER LOG & ACTIVITY", "SYNCED DAILY", PALETTE["teal"]),
        "timeline.svg": make_timeline(),
        "nodes.svg": make_nodes(),
        "build-safesurf.svg": make_build_card("SCENE 01 // AI SECURITY", "SafeSurf — Phishing URL Detection Platform", "TensorFlow Deep Neural Network + FastAPI + Live WHOIS, SSL & Domain Age", "SHIPPED", PALETTE["coral"]),
        "build-rag.svg": make_build_card("SCENE 02 // RETRIEVAL", "RAG Document Chatbot", "Context-Grounded PDF Q&A via LangChain, ChromaDB & Hugging Face Embeddings", "SHIPPED", PALETTE["teal"]),
        "build-llm.svg": make_build_card("SCENE 03 // DEEP LEARNING", "LLMs from Scratch (Local CUDA)", "GPT-Style Transformer Blocks, Multi-Head Attention & Training Loops in PyTorch", "SHIPPED", PALETTE["sky"]),
        "build-emailerss.svg": make_build_card("SCENE 04 // B2B SAAS", "emailerss — AI Email Workflow Workspace", "Multi-Provider LLM Architecture · FastAPI + Next.js + Automated CI Checks", "BUILDING", PALETTE["gold"]),
        "shelf.svg": make_shelf(),
        "badges.svg": make_badges(),
        "pipeline.svg": make_pipeline(),
        "footer-cta.svg": make_footer_cta(),
    }
    for name, content in files.items():
        (out_dir / name).write_text(content, encoding="utf-8")
    return files


def build_scoreboard(out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    stats = fetch_github_stats()
    (out_dir / "scoreboard.svg").write_text(make_scoreboard(stats), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--assets", action="store_true", help="Rebuild static SVGs into assets/")
    parser.add_argument("--scoreboard", action="store_true", help="Build live scoreboard into dist/")
    args = parser.parse_args()

    if args.assets:
        files = build_static_assets(Path("assets"))
        print(f"Generated {len(files)} SVGs in assets/")
    if args.scoreboard or not args.assets:
        build_scoreboard(Path("dist"))
        print("Generated dist/scoreboard.svg")


if __name__ == "__main__":
    main()
