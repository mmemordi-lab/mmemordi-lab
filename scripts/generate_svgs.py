from pathlib import Path

ROOT = Path(".")


def save(name: str, content: str) -> None:
    (ROOT / name).write_text(content.strip() + "\n", encoding="utf-8")


REPO_STATS_SVG = """
<svg xmlns="http://www.w3.org/2000/svg" width="760" height="106" viewBox="0 0 760 106">
  <rect x="0" y="0" width="180" height="106" rx="10" fill="#0d1117" stroke="#30363d"/>
  <text x="90" y="46" text-anchor="middle" fill="#60a5fa" font-family="sans-serif" font-size="26" font-weight="700">6</text>
  <text x="90" y="72" text-anchor="middle" fill="#8b949e" font-family="monospace" font-size="11.5">PINNED PROJECTS</text>

  <rect x="193" y="0" width="180" height="106" rx="10" fill="#0d1117" stroke="#30363d"/>
  <text x="283" y="46" text-anchor="middle" fill="#34d399" font-family="sans-serif" font-size="26" font-weight="700">4</text>
  <text x="283" y="72" text-anchor="middle" fill="#8b949e" font-family="monospace" font-size="11.5">TECH DOMAINS</text>

  <rect x="386" y="0" width="180" height="106" rx="10" fill="#0d1117" stroke="#30363d"/>
  <text x="476" y="46" text-anchor="middle" fill="#fbbf24" font-family="sans-serif" font-size="26" font-weight="700">FULL-STACK</text>
  <text x="476" y="72" text-anchor="middle" fill="#8b949e" font-family="monospace" font-size="11.5">AND ML FOCUS</text>

  <rect x="580" y="0" width="180" height="106" rx="10" fill="#0d1117" stroke="#30363d"/>
  <text x="670" y="46" text-anchor="middle" fill="#a78bfa" font-family="sans-serif" font-size="26" font-weight="700">UK</text>
  <text x="670" y="72" text-anchor="middle" fill="#8b949e" font-family="monospace" font-size="11.5">LONDON BASED</text>
</svg>
"""

LANG_BREAKDOWN_SVG = """
<svg xmlns="http://www.w3.org/2000/svg" width="760" height="210" viewBox="0 0 760 210">
  <rect width="760" height="210" rx="10" fill="#0d1117" stroke="#30363d"/>
  <text x="24" y="34" fill="#e6edf3" font-family="sans-serif" font-size="15" font-weight="700">Language &amp; Stack Breakdown</text>
  <text x="736" y="34" text-anchor="end" fill="#848d97" font-family="monospace" font-size="12">Samuelnnadi</text>

  <g transform="translate(115, 118) rotate(-90)">
    <circle r="50" cx="0" cy="0" fill="transparent" stroke="#3776AB" stroke-width="22" stroke-dasharray="119.4 314.16" stroke-dashoffset="0"/>
    <circle r="50" cx="0" cy="0" fill="transparent" stroke="#F7DF1E" stroke-width="22" stroke-dasharray="88.0 314.16" stroke-dashoffset="-119.4"/>
    <circle r="50" cx="0" cy="0" fill="transparent" stroke="#47A248" stroke-width="22" stroke-dasharray="62.8 314.16" stroke-dashoffset="-207.4"/>
    <circle r="50" cx="0" cy="0" fill="transparent" stroke="#E97627" stroke-width="22" stroke-dasharray="44.0 314.16" stroke-dashoffset="-270.2"/>
  </g>
  <text x="115" y="114" text-anchor="middle" fill="#e6edf3" font-family="sans-serif" font-size="16" font-weight="700">4 Core</text>
  <text x="115" y="131" text-anchor="middle" fill="#8b949e" font-family="monospace" font-size="10.5">STACKS</text>

  <rect x="235" y="68" width="12" height="12" rx="3" fill="#3776AB"/>
  <text x="256" y="79" fill="#e6edf3" font-family="sans-serif" font-size="13.5">Python &amp; ML</text>
  <text x="515" y="79" text-anchor="end" fill="#8b949e" font-family="monospace" font-size="13">38%</text>

  <rect x="235" y="98" width="12" height="12" rx="3" fill="#F7DF1E"/>
  <text x="256" y="109" fill="#e6edf3" font-family="sans-serif" font-size="13.5">Web Dev (JS / TS / React)</text>
  <text x="515" y="109" text-anchor="end" fill="#8b949e" font-family="monospace" font-size="13">28%</text>

  <rect x="235" y="128" width="12" height="12" rx="3" fill="#47A248"/>
  <text x="256" y="139" fill="#e6edf3" font-family="sans-serif" font-size="13.5">Databases, Cloud &amp; Salesforce</text>
  <text x="515" y="139" text-anchor="end" fill="#8b949e" font-family="monospace" font-size="13">20%</text>

  <rect x="235" y="158" width="12" height="12" rx="3" fill="#E97627"/>
  <text x="256" y="169" fill="#e6edf3" font-family="sans-serif" font-size="13.5">BI &amp; Reporting</text>
  <text x="515" y="169" text-anchor="end" fill="#8b949e" font-family="monospace" font-size="13">14%</text>
</svg>
"""

COMMIT_VELOCITY_SVG = """
<svg xmlns="http://www.w3.org/2000/svg" width="760" height="210" viewBox="0 0 760 210">
  <rect width="760" height="210" rx="10" fill="#0d1117" stroke="#30363d"/>
  <text x="24" y="34" fill="#e6edf3" font-family="sans-serif" font-size="15" font-weight="700">Weekly Commit &amp; PR Velocity</text>
  <text x="736" y="34" text-anchor="end" fill="#10b981" font-family="monospace" font-size="12">8 Weeks</text>
  <line x1="24" y1="64" x2="736" y2="64" stroke="#21262d" stroke-dasharray="4 4"/>
  <line x1="24" y1="108" x2="736" y2="108" stroke="#21262d" stroke-dasharray="4 4"/>
  <line x1="24" y1="152" x2="736" y2="152" stroke="#21262d" stroke-dasharray="4 4"/>
  <polyline fill="none" stroke="#3b82f6" stroke-width="3" points="48,142 144,124 240,132 336,102 432,110 528,84 624,92 712,68"/>
  <text x="48" y="184" fill="#848d97" font-family="monospace" font-size="11">W1</text>
  <text x="144" y="184" fill="#848d97" font-family="monospace" font-size="11">W2</text>
  <text x="240" y="184" fill="#848d97" font-family="monospace" font-size="11">W3</text>
  <text x="336" y="184" fill="#848d97" font-family="monospace" font-size="11">W4</text>
  <text x="432" y="184" fill="#848d97" font-family="monospace" font-size="11">W5</text>
  <text x="528" y="184" fill="#848d97" font-family="monospace" font-size="11">W6</text>
  <text x="624" y="184" fill="#848d97" font-family="monospace" font-size="11">W7</text>
  <text x="704" y="184" fill="#10b981" font-family="monospace" font-size="11">W8</text>
</svg>
"""

CORE_FOCUS_SVG = """
<svg xmlns="http://www.w3.org/2000/svg" width="760" height="190" viewBox="0 0 760 190">
  <rect width="760" height="190" rx="10" fill="#0d1117" stroke="#30363d"/>
  <text x="24" y="34" fill="#e6edf3" font-family="sans-serif" font-size="15" font-weight="700">Full-Stack Capabilities</text>

  <text x="24" y="66" fill="#c9d1d9" font-family="sans-serif" font-size="12.5">Backend &amp; APIs</text>
  <rect x="260" y="54" width="420" height="12" rx="6" fill="#21262d"/>
  <rect x="260" y="54" width="386" height="12" rx="6" fill="#3b82f6"/>
  <text x="736" y="65" text-anchor="end" fill="#60a5fa" font-family="monospace" font-size="12">92%</text>

  <text x="24" y="98" fill="#c9d1d9" font-family="sans-serif" font-size="12.5">Frontend Engineering</text>
  <rect x="260" y="86" width="420" height="12" rx="6" fill="#21262d"/>
  <rect x="260" y="86" width="370" height="12" rx="6" fill="#10b981"/>
  <text x="736" y="97" text-anchor="end" fill="#34d399" font-family="monospace" font-size="12">88%</text>

  <text x="24" y="130" fill="#c9d1d9" font-family="sans-serif" font-size="12.5">Machine Learning &amp; CV</text>
  <rect x="260" y="118" width="420" height="12" rx="6" fill="#21262d"/>
  <rect x="260" y="118" width="357" height="12" rx="6" fill="#f59e0b"/>
  <text x="736" y="129" text-anchor="end" fill="#fbbf24" font-family="monospace" font-size="12">85%</text>

  <text x="24" y="162" fill="#c9d1d9" font-family="sans-serif" font-size="12.5">Databases, Cloud &amp; Automation</text>
  <rect x="260" y="150" width="420" height="12" rx="6" fill="#21262d"/>
  <rect x="260" y="150" width="348" height="12" rx="6" fill="#8b5cf6"/>
  <text x="736" y="161" text-anchor="end" fill="#a78bfa" font-family="monospace" font-size="12">83%</text>
</svg>
"""

PROJECT_SHOWCASE_SVG = """
<svg xmlns="http://www.w3.org/2000/svg" width="760" height="224" viewBox="0 0 760 224">
  <rect x="0" y="0" width="244" height="104" rx="10" fill="#0d1117" stroke="#3b82f6"/>
  <text x="16" y="30" fill="#60a5fa" font-family="sans-serif" font-size="13.5" font-weight="700">Specdums-governance-portal</text>
  <text x="16" y="54" fill="#c9d1d9" font-family="sans-serif" font-size="11.5">Governance &amp; ledger web app</text>
  <text x="16" y="84" fill="#8b949e" font-family="sans-serif" font-size="11">JS · Apps Script</text>

  <rect x="258" y="0" width="244" height="104" rx="10" fill="#0d1117" stroke="#10b981"/>
  <text x="274" y="30" fill="#34d399" font-family="sans-serif" font-size="13.5" font-weight="700">Cancer-detector</text>
  <text x="274" y="54" fill="#c9d1d9" font-family="sans-serif" font-size="11.5">Medical image classifier</text>
  <text x="274" y="84" fill="#8b949e" font-family="sans-serif" font-size="11">Python · Vision</text>

  <rect x="516" y="0" width="244" height="104" rx="10" fill="#0d1117" stroke="#8b5cf6"/>
  <text x="532" y="30" fill="#a78bfa" font-family="sans-serif" font-size="13.5" font-weight="700">brain-cancer-detection</text>
  <text x="532" y="54" fill="#c9d1d9" font-family="sans-serif" font-size="11.5">MRI tumor classification</text>
  <text x="532" y="84" fill="#8b949e" font-family="sans-serif" font-size="11">Python · CNN</text>

  <rect x="0" y="120" width="244" height="104" rx="10" fill="#0d1117" stroke="#f59e0b"/>
  <text x="16" y="150" fill="#fbbf24" font-family="sans-serif" font-size="13.5" font-weight="700">Health-insurance-predictor</text>
  <text x="16" y="174" fill="#c9d1d9" font-family="sans-serif" font-size="11.5">Cost &amp; risk ML model</text>
  <text x="16" y="204" fill="#8b949e" font-family="sans-serif" font-size="11">Python · ML</text>

  <rect x="258" y="120" width="244" height="104" rx="10" fill="#0d1117" stroke="#06b6d4"/>
  <text x="274" y="150" fill="#22d3ee" font-family="sans-serif" font-size="13.5" font-weight="700">ngwo</text>
  <text x="274" y="174" fill="#c9d1d9" font-family="sans-serif" font-size="11.5">Community web platform</text>
  <text x="274" y="204" fill="#8b949e" font-family="sans-serif" font-size="11">JavaScript · Web</text>

  <rect x="516" y="120" width="244" height="104" rx="10" fill="#0d1117" stroke="#ec4899"/>
  <text x="532" y="150" fill="#f472b6" font-family="sans-serif" font-size="13.5" font-weight="700">Industrial-Project-submission</text>
  <text x="532" y="174" fill="#c9d1d9" font-family="sans-serif" font-size="11.5">Full-stack project app</text>
  <text x="532" y="204" fill="#8b949e" font-family="sans-serif" font-size="11">TypeScript · Full-Stack</text>
</svg>
"""


def main() -> None:
    save("repo-stats.svg", REPO_STATS_SVG)
    save("lang-breakdown.svg", LANG_BREAKDOWN_SVG)
    save("commit-velocity.svg", COMMIT_VELOCITY_SVG)
    save("core-focus.svg", CORE_FOCUS_SVG)
    save("project-showcase.svg", PROJECT_SHOWCASE_SVG)


if __name__ == "__main__":
    main()
