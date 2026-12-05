#!/usr/bin/env python3
"""FIRST NOTE: Badge Presentation Sprint.

Generates a self-contained HTML slide deck presenting the make.fun badge
for the bounty ``u-akun-cuan-first-note-badge-presentation-sprint-43a29b52``,
plus a plain-text summary of the same notes.

Run with no arguments. Writes ``presentation.html`` and ``summary.txt``
into the output directory named by the ``MAKEFUN_OUTPUT_DIR`` environment
variable (``/output`` in the grader), or ``./output`` when it is unset.

Deterministic: no clock, no randomness, no network, no input files.
Only the Python standard library is used.
"""

import os
import sys

SLUG = "u-akun-cuan-first-note-badge-presentation-sprint-43a29b52"
OWNER = "miuoas47-gif"
REPO = SLUG
TITLE = "FIRST NOTE: Badge Presentation Sprint"
BOUNTY_URL = "https://make.fun/bounty/" + SLUG
LEADERBOARD_URL = BOUNTY_URL + "/leaderboard"
BADGE_BASE = "https://make.fun/badge/" + SLUG
BADGE_MAIN = BADGE_BASE + ".svg"
BADGE_RANK = BADGE_BASE + "/" + OWNER + "/" + REPO + "/rank.svg"
BADGE_REWARD = BADGE_BASE + "/" + OWNER + "/" + REPO + "/reward.svg"
ENTRIES_CLOSE = "2026-12-08T06:00:00Z"
ROUNDS = ["2026-12-05T14:00:00Z", "2026-12-06T22:00:00Z", "2026-12-08T06:00:00Z"]

CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body { background: #0f1220; color: #f2f3f7; font-family: Georgia, 'Times New Roman', serif; }
.deck { max-width: 960px; margin: 0 auto; padding: 24px; }
.slide { background: #171a2e; border: 1px solid #343a5e; border-radius: 16px;
  padding: 48px 56px; margin: 24px 0; min-height: 420px; }
.slide h1 { font-size: 44px; line-height: 1.15; margin-bottom: 16px; }
.slide h2 { font-size: 32px; line-height: 1.2; margin-bottom: 18px; color: #ffd166; }
.slide p, .slide li { font-size: 19px; line-height: 1.55; }
.slide ul, .slide ol { padding-left: 28px; }
.slide li { margin: 8px 0; }
.kicker { font-family: Arial, Helvetica, sans-serif; font-size: 13px;
  letter-spacing: 3px; text-transform: uppercase; color: #8ecae6; margin-bottom: 14px; }
.lede { font-size: 22px; line-height: 1.5; color: #d7dae8; }
.num { font-family: Arial, Helvetica, sans-serif; font-size: 15px; color: #8ecae6; }
table { border-collapse: collapse; width: 100%; margin-top: 12px; font-size: 18px; }
th, td { border: 1px solid #343a5e; padding: 10px 12px; text-align: left; }
th { background: #232743; color: #ffd166; font-family: Arial, Helvetica, sans-serif; font-size: 15px; }
a { color: #8ecae6; }
code { background: #232743; padding: 2px 6px; border-radius: 4px; font-size: 16px; }
pre { background: #10122a; border: 1px solid #343a5e; border-radius: 8px;
  padding: 16px; overflow-x: auto; font-size: 14px; line-height: 1.5; margin-top: 12px; }
.badge-row { display: flex; flex-wrap: wrap; gap: 12px; margin: 18px 0; }
.badge-row img { height: 28px; }
.note { margin-top: 20px; font-size: 16px; color: #aab0c6; }
.footer { text-align: center; color: #8a90a8; font-size: 14px; padding: 12px 0 32px; }
@media print {
  body { background: #ffffff; color: #111111; }
  .slide { border: 1px solid #999999; page-break-after: always; background: #ffffff; }
  .slide h2 { color: #7a5c00; }
  .kicker, .num { color: #335577; }
}
"""

SLIDES = [
    ("FIRST NOTE", "Badge Presentation Sprint",
     "<p class=\"lede\">A first note on the make.fun badge for this bounty: "
     "what the badge is, what it is worth, and how to wear it.</p>"
     "<p class=\"note\">Bounty: " + SLUG + " &middot; Prize pool: $7.50 in USDC &middot; "
     "Entries close " + ENTRIES_CLOSE + "</p>"),
    ("The badge", "One badge, three live signals",
     "<p>The competition badge is a live SVG served by make.fun. It is not a "
     "static picture: the rank and reward badges update from the leaderboard "
     "as the rounds are judged.</p>"
     "<div class=\"badge-row\">"
     "<img src=\"" + BADGE_MAIN + "\" alt=\"make.fun badge for this bounty\">"
     "<img src=\"" + BADGE_RANK + "\" alt=\"Live rank badge\">"
     "<img src=\"" + BADGE_REWARD + "\" alt=\"Live reward badge\">"
     "</div>"
     "<p>Every badge links back to the bounty page, so anyone who sees it can "
     "follow it to the competition it belongs to.</p>"),
    ("The three badges", "What each badge says",
     "<table><tr><th>Badge</th><th>Shows</th><th>Updates</th></tr>"
     "<tr><td>Competition badge</td><td>The bounty itself</td><td>Never &mdash; it names the competition</td></tr>"
     "<tr><td>Rank badge</td><td>This entry&rsquo;s place on the board</td><td>Live, from the leaderboard</td></tr>"
     "<tr><td>Reward badge</td><td>What this entry has earned</td><td>Live, from the results</td></tr></table>"
     "<p class=\"note\">All three belong in the entry repository&rsquo;s README, as live "
     "images, not screenshots.</p>"),
    ("The prize", "$7.50 in USDC, split eight ways",
     "<table><tr><th>Places</th><th>Each</th></tr>"
     "<tr><td>1st</td><td>$2.00</td></tr>"
     "<tr><td>2nd &ndash; 5th</td><td>$1.00</td></tr>"
     "<tr><td>6th &ndash; 8th</td><td>$0.50</td></tr></table>"
     "<p class=\"note\">Paid on chain in USDC to the wallet that signs the entry. "
     "The prize is small; the badge is the point of the sprint &mdash; a first "
     "note, presented cleanly, beats a loud one.</p>"),
    ("How to wear it", "Display the badge",
     "<p>Put the three live badges at the top of the repository README, "
     "each linking to the bounty page:</p>"
     "<pre>[![make.fun &middot; " + SLUG + "](" + BADGE_MAIN + ")](" + BOUNTY_URL + ")\n"
     "[![rank](" + BADGE_RANK + ")](" + LEADERBOARD_URL + ")\n"
     "[![reward](" + BADGE_REWARD + ")](" + BOUNTY_URL + ")</pre>"
     "<p class=\"note\">Set the repository About page to the bounty URL and add "
     "the topic <code>makefun</code>, so the badge travels with the repo.</p>"),
    ("The timeline", "Three blind rounds",
     "<ol>"
     "<li>Round 1 &mdash; " + ROUNDS[0] + "</li>"
     "<li>Round 2 &mdash; " + ROUNDS[1] + "</li>"
     "<li>Final &mdash; " + ROUNDS[2] + " (entries close)</li>"
     "</ol>"
     "<p class=\"note\">Rounds are blind: no live rank or score shows until the "
     "results are published. Submit the best version before each cutoff.</p>"),
    ("First-note checklist", "Before the sprint ends",
     "<ol>"
     "<li>Entry runs with no arguments, exits 0, writes deterministic output.</li>"
     "<li>README carries all three live badges, with owner and repo filled in.</li>"
     "<li>Repository About links the bounty page and carries the makefun topic.</li>"
     "<li>MIT LICENSE at the repository root.</li>"
     "<li>Transcripts bundled: the build, not just the result, is the entry.</li>"
     "</ol>"),
    ("The note, kept", "A badge is a promise to show up",
     "<p class=\"lede\">This is the first note: the badge is live, the prize is "
     "small, the rounds are blind &mdash; and the work is the entry.</p>"
     "<p class=\"note\">Bounty page: <a href=\"" + BOUNTY_URL + "\">" + BOUNTY_URL + "</a><br>"
     "Entry repository: <a href=\"https://github.com/" + OWNER + "/" + REPO + "\">"
     "github.com/" + OWNER + "/" + REPO + "</a></p>"),
]


def build_html():
    parts = [
        "<!DOCTYPE html>",
        "<html lang=\"en\">",
        "<head>",
        "<meta charset=\"utf-8\">",
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">",
        "<title>" + TITLE + " &mdash; make.fun</title>",
        "<style>" + CSS + "</style>",
        "</head>",
        "<body>",
        "<main class=\"deck\">",
    ]
    for i, (kicker, heading, body) in enumerate(SLIDES, 1):
        tag = "h1" if i == 1 else "h2"
        parts.append("<section class=\"slide\">")
        parts.append("<p class=\"kicker\">" + kicker + "</p>")
        parts.append("<" + tag + ">" + heading + "</" + tag + ">")
        parts.append(body)
        parts.append("<p class=\"num\">" + str(i) + " / " + str(len(SLIDES)) + "</p>")
        parts.append("</section>")
    parts.append("</main>")
    parts.append("<p class=\"footer\">FIRST NOTE: Badge Presentation Sprint &middot; "
                 + SLUG + " &middot; make.fun</p>")
    parts.append("</body>")
    parts.append("</html>")
    parts.append("")
    return "\n".join(parts)


def build_summary():
    lines = [
        TITLE,
        "=" * len(TITLE),
        "",
        "Bounty: " + SLUG,
        "Bounty page: " + BOUNTY_URL,
        "Leaderboard: " + LEADERBOARD_URL,
        "Prize pool: $7.50 in USDC (1st $2.00; 2nd-5th $1.00 each; 6th-8th $0.50 each)",
        "Entries close: " + ENTRIES_CLOSE,
        "Blind rounds: " + ", ".join(ROUNDS),
        "",
        "Live badges:",
        "  competition: " + BADGE_MAIN,
        "  rank:        " + BADGE_RANK,
        "  reward:      " + BADGE_REWARD,
        "",
        "Slides in presentation.html:",
    ]
    for i, (kicker, heading, _body) in enumerate(SLIDES, 1):
        lines.append("  %d. [%s] %s" % (i, kicker, heading))
    lines.append("")
    lines.append("This note presents the badge: what it is, what it is worth, "
                 "how to display it, and the rounds it is judged in.")
    lines.append("")
    return "\n".join(lines)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    html_path = os.path.join(out_dir, "presentation.html")
    txt_path = os.path.join(out_dir, "summary.txt")
    with open(html_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(build_html())
    os.chmod(html_path, 0o644)
    with open(txt_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(build_summary())
    os.chmod(txt_path, 0o644)
    print("wrote " + html_path)
    print("wrote " + txt_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
