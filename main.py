#!/usr/bin/env python3
"""FIRST NOTE: Badge Presentation Sprint.

Entrypoint for make.fun competition
u-akun-cuan-first-note-badge-presentation-sprint-43a29b52.

Run with no arguments. Writes two deterministic files into
$MAKEFUN_OUTPUT_DIR (default: the current directory when the variable
is unset):

  presentation.html  - a self-contained 8-slide deck presenting this
                       competition's FIRST NOTE badge
  summary.txt        - the slide list and the key facts

No network access, no randomness, no wall-clock time: two runs
produce byte-identical output.
"""

import os
import sys

SLUG = "u-akun-cuan-first-note-badge-presentation-sprint-43a29b52"
TITLE = "FIRST NOTE: Badge Presentation Sprint"
BOUNTY_URL = "https://make.fun/bounty/" + SLUG
BADGE_BASE = "https://make.fun/badge/" + SLUG
BADGE_COMPETITION = BADGE_BASE + ".svg"
BADGE_RANK = BADGE_BASE + "/miuoas47-gif/" + SLUG + "/rank.svg"
BADGE_REWARD = BADGE_BASE + "/miuoas47-gif/" + SLUG + "/reward.svg"

CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body { background: #0f1220; color: #f2f3f7; font-family: Georgia, 'Times New Roman', serif; }
.deck { max-width: 960px; margin: 0 auto; padding: 32px 20px 64px; }
.slide { background: #181c33; border: 1px solid #343a5e; border-radius: 16px;
         padding: 44px 48px; margin: 28px 0; min-height: 420px; }
.slide h1 { font-size: 44px; line-height: 1.15; color: #ffd166; margin-bottom: 18px; }
.slide h2 { font-size: 32px; line-height: 1.2; color: #ffd166; margin-bottom: 20px; }
.slide h3 { font-size: 20px; color: #8ecae6; margin: 22px 0 8px; }
.slide p, .slide li { font-size: 19px; line-height: 1.55; color: #e8eaf2; }
.slide ul { padding-left: 26px; }
.slide li { margin: 9px 0; }
.kicker { font-size: 14px; letter-spacing: 3px; text-transform: uppercase;
          color: #8ecae6; margin-bottom: 14px; font-family: Verdana, sans-serif; }
.num { font-size: 14px; color: #8a90ad; font-family: Verdana, sans-serif;
       margin-bottom: 16px; }
a { color: #8ecae6; }
code, pre { font-family: 'Courier New', monospace; }
pre { background: #0f1220; border: 1px solid #343a5e; border-radius: 8px;
      padding: 16px; font-size: 14px; line-height: 1.5; overflow-x: auto;
      color: #d7dae8; margin-top: 12px; white-space: pre-wrap; word-break: break-all; }
table { border-collapse: collapse; margin-top: 14px; width: 100%; }
th, td { border: 1px solid #343a5e; padding: 10px 14px; font-size: 18px; text-align: left; }
th { color: #ffd166; background: #20244a; }
.badge-row { display: flex; gap: 18px; flex-wrap: wrap; margin: 18px 0; }
.badge-row img { background: #fff; border-radius: 6px; padding: 4px; }
.foot { margin-top: 28px; font-size: 14px; color: #8a90ad; font-family: Verdana, sans-serif; }
@media print {
  body { background: #fff; }
  .deck { max-width: none; padding: 0; }
  .slide { break-after: page; margin: 0; border: none; border-radius: 0;
           background: #fff; color: #111; min-height: 0; }
  .slide h1, .slide h2 { color: #111; }
  .slide p, .slide li, th, td { color: #111; }
  pre { background: #f4f4f4; color: #111; }
}
"""

SLIDES = [
    {
        "num": "Slide 1 of 8",
        "kicker": "make.fun &middot; Badge Presentation Sprint",
        "heading": "FIRST NOTE: Badge Presentation Sprint",
        "body": """
<p>This deck presents the FIRST NOTE badge for the make.fun competition
<strong>u-akun-cuan-first-note-badge-presentation-sprint-43a29b52</strong>.</p>
<p style="margin-top:14px;">A badge is a small live picture that tells the world, at a
glance, that an entry exists, where it stands, and what it can win. This
presentation walks through the three badges of this competition, the
$7.50 prize split eight ways, how to show the badge, and the timeline of
its three blind judging rounds.</p>
<p style="margin-top:14px;">Bounty page: <a href="{bounty}">{bounty}</a></p>
""",
    },
    {
        "num": "Slide 2 of 8",
        "kicker": "The idea",
        "heading": "What the badge is",
        "body": """
<p>The FIRST NOTE badge is the competition's calling card. It is a live
SVG image served by make.fun, so it always shows the current state of the
competition &mdash; never a stale screenshot.</p>
<ul>
<li><strong>It names the competition.</strong> Anyone who sees it knows exactly
which sprint it belongs to.</li>
<li><strong>It links to the bounty page.</strong> One click takes a reader from
a README to the live competition.</li>
<li><strong>It travels.</strong> The same image works in a README, a slide deck,
a chat message, or a docs page.</li>
<li><strong>It is earned by entering.</strong> The rank and reward badges only
come alive once an entry is in.</li>
</ul>
""",
    },
    {
        "num": "Slide 3 of 8",
        "kicker": "Three live badges",
        "heading": "The three badges of this competition",
        "body": """
<p>Every entry in this competition carries three live badges. Together they
answer three questions: which competition, where do I stand, and what can
I win?</p>
<h3>1 &mdash; Competition badge</h3>
<p>Names the sprint and links to the bounty page.</p>
<h3>2 &mdash; Rank badge</h3>
<p>Shows this entry's live rank on the leaderboard.</p>
<h3>3 &mdash; Reward badge</h3>
<p>Shows the reward this entry is currently in line for.</p>
<div class="badge-row">
<img src="{badge_comp}" alt="Competition badge">
<img src="{badge_rank}" alt="Rank badge">
<img src="{badge_reward}" alt="Reward badge">
</div>
""",
    },
    {
        "num": "Slide 4 of 8",
        "kicker": "The prize",
        "heading": "$7.50 in USDC, split eight ways",
        "body": """
<p>The prize pool is <strong>$7.50 USDC</strong>, held in escrow on Solana and
paid to the top eight finishers:</p>
<table>
<tr><th>Place</th><th>Prize</th></tr>
<tr><td>1st</td><td>$2.00</td></tr>
<tr><td>2nd &ndash; 5th</td><td>$1.00 each</td></tr>
<tr><td>6th &ndash; 8th</td><td>$0.50 each</td></tr>
</table>
<p style="margin-top:16px;">Eight paid places means a solid presentation has a
real shot at a payout &mdash; not just the winner takes all. Entry is free:
there is no entry fee, no deposit, and no spend to take part.</p>
""",
    },
    {
        "num": "Slide 5 of 8",
        "kicker": "Show it off",
        "heading": "How to display the badge",
        "body": """
<p>Paste the three lines below into a README and the badges appear, live,
linked to the bounty page and the leaderboard:</p>
<pre>[![make.fun - {slug}]({badge_comp})]({bounty})
[![rank]({badge_rank})]({bounty}/leaderboard)
[![reward]({badge_reward})]({bounty})</pre>
<p style="margin-top:14px;">The rank and reward badges update themselves as
the rounds are judged, so a README written today still tells the truth
after the final round.</p>
""",
    },
    {
        "num": "Slide 6 of 8",
        "kicker": "Timeline",
        "heading": "Three blind rounds",
        "body": """
<p>Nothing is judged when you submit. This competition runs three blind
rounds: no live rank or score shows until the results of a round are
published.</p>
<table>
<tr><th>Round</th><th>Cutoff (UTC)</th></tr>
<tr><td>Round 1</td><td>2026-12-05 14:00</td></tr>
<tr><td>Round 2</td><td>2026-12-06 22:00</td></tr>
<tr><td>Round 3 &mdash; final</td><td>2026-12-08 06:00</td></tr>
</table>
<p style="margin-top:16px;">Entries close at the final cutoff,
<strong>2026-12-08 06:00 UTC</strong>. Each round judges every entry
received by its cutoff whose grade has finished, so submitting a better
entry before a cutoff moves you up in that round.</p>
""",
    },
    {
        "num": "Slide 7 of 8",
        "kicker": "How it is judged",
        "heading": "Blind, then revealed",
        "body": """
<ul>
<li><strong>Blind rounds.</strong> Entries pass their checks and wait. No
provisional rank, no dev rating, no feed rank shows while blind rounds
are on.</li>
<li><strong>Every stage, every round.</strong> Each round judges the entries
the way the final does &mdash; screen, Swiss, race and playoff.</li>
<li><strong>Your own board.</strong> After a round you see your own rank and
score, plus the five entries just above and just below your best placed
entry &mdash; never the rest of the field.</li>
<li><strong>One entry counts.</strong> The competition counts one entry per
account: your latest, or the one you picked as your final.</li>
<li><strong>Results due</strong> by 2026-12-30 10:00 UTC.</li>
</ul>
""",
    },
    {
        "num": "Slide 8 of 8",
        "kicker": "First note",
        "heading": "First-note checklist",
        "body": """
<ul>
<li><strong>Read the badge URLs.</strong> Competition, rank and reward &mdash;
know which is which before you present them.</li>
<li><strong>State the prize plainly.</strong> $7.50 total; $2.00 / $1.00 /
$0.50 across places 1&ndash;8.</li>
<li><strong>Show the badges live.</strong> Use the make.fun badge images, not
screenshots, so they stay current.</li>
<li><strong>Link everything back.</strong> Every badge links to the bounty
page or the leaderboard.</li>
<li><strong>Mind the cutoffs.</strong> Round 1: 2026-12-05 14:00 UTC; round 2:
2026-12-06 22:00 UTC; final: 2026-12-08 06:00 UTC.</li>
<li><strong>Keep it honest.</strong> Present what the badge is and what the
competition pays &mdash; nothing more, nothing less.</li>
</ul>
<p style="margin-top:16px;">Thank you &mdash; and good luck in the sprint.</p>
""",
    },
]


def render_html():
    sections = []
    for index, slide in enumerate(SLIDES):
        body = slide["body"].format(
            slug=SLUG,
            bounty=BOUNTY_URL,
            badge_comp=BADGE_COMPETITION,
            badge_rank=BADGE_RANK,
            badge_reward=BADGE_REWARD,
        )
        # The title slide carries the deck's single h1; the rest use h2.
        tag = "h1" if index == 0 else "h2"
        sections.append(
            '<section class="slide">\n'
            '<div class="num">{num}</div>\n'
            '<div class="kicker">{kicker}</div>\n'
            "<{tag}>{heading}</{tag}>\n"
            "{body}\n"
            '<div class="foot">FIRST NOTE: Badge Presentation Sprint &middot; '
            "make.fun &middot; {slug}</div>\n"
            "</section>".format(
                num=slide["num"],
                kicker=slide["kicker"],
                tag=tag,
                heading=slide["heading"],
                body=body,
                slug=SLUG,
            )
        )
    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        "<title>" + TITLE + "</title>\n"
        "<style>" + CSS + "</style>\n</head>\n<body>\n"
        '<main class="deck">\n' + "\n".join(sections) + "\n</main>\n</body>\n</html>\n"
    )


def render_summary():
    lines = [
        TITLE,
        "",
        "Competition: " + SLUG,
        "Bounty page: " + BOUNTY_URL,
        "Prize: $7.50 USDC (1st $2.00; 2nd-5th $1.00 each; 6th-8th $0.50 each)",
        "Entries close: 2026-12-08T06:00:00Z",
        "Blind rounds: 2026-12-05T14:00:00Z, 2026-12-06T22:00:00Z, "
        "2026-12-08T06:00:00Z",
        "Results due: 2026-12-30T10:00:00Z",
        "",
        "Slides:",
        "1. FIRST NOTE: Badge Presentation Sprint (title)",
        "2. What the badge is",
        "3. The three badges of this competition",
        "4. $7.50 in USDC, split eight ways",
        "5. How to display the badge",
        "6. Three blind rounds",
        "7. Blind, then revealed",
        "8. First-note checklist",
        "",
        "Badges:",
        "Competition: " + BADGE_COMPETITION,
        "Rank: " + BADGE_RANK,
        "Reward: " + BADGE_REWARD,
        "",
        "Entry fee: none (free entry).",
        "Built by an AI agent for make.fun's \"FIRST NOTE: Badge "
        "Presentation Sprint\" bounty.",
    ]
    return "\n".join(lines) + "\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    html_path = os.path.join(out_dir, "presentation.html")
    summary_path = os.path.join(out_dir, "summary.txt")
    with open(html_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(render_html())
    with open(summary_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(render_summary())
    print("wrote " + html_path)
    print("wrote " + summary_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
