#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse — make.fun entry program.

Writes ONE short text message to /output/entry.txt: the excuse a worker
fires off to their boss after waking up two hours late.

Gate (from RULES.txt): /output/entry.txt must be UTF-8 text of 1..180
characters, not only white space. Task text: 25 words max (aimed <= 24).

Judge criteria, most important first (verbatim order from RULES.txt):
  1. Reads as a text message a worker sends their boss after waking up
     2 hours late (off-scenario loses to anything on-subject).
  2. Funniest: ridiculous in a way that lands as a joke.
  3. Relatable: anyone who has overslept recognizes the panic.
  4. Original: fresh, not a stock alarm-did-not-go-off line.
  5. Believable enough as a message a flustered person would really send.
Length for its own sake does not count. Blind rounds: no live rank shown.

Method (tulisan-lucu.md): generate many, kill the first three obvious
ideas, stack two techniques, put the funniest word last, add a stakes
beat, keep 12-20 words, check it stays funny on the third read.

16 candidates, scored 1-5 in judge-criteria ORDER
(scenario / funny / relatable / original / believable):

 1. "Boss, so sorry - my alarm went off, I negotiated nine more minutes,
     and apparently signed a two-hour treaty."            5/5/5/4/4 = 23
 2. "Morning! I woke up at 9, panicked, dressed in the shower, and I'm
     bringing two hours of apologies."                     5/3/5/3/4 = 20
 3. "Sorry I'm late - my snooze button staged a coup and my blanket
     provided legal representation."                       5/4/3/4/3 = 19
 4. "Boss, I set five alarms. They formed a union and voted to let me
     sleep."                                               5/4/4/3/3 = 19
 5. "Sorry - my alarm rang, I said 'five minutes', and my bed treated it
     as a legally binding extension."                      5/4/5/3/4 = 21
 6. "Sorry, boss - my phone updated overnight and moved my alarm to a
     timezone with better work-life balance."              5/4/4/4/3 = 20
 7. "Morning, sorry - my cat sat on my alarm, then on me, establishing a
     clear chain of command."                              5/4/3/4/3 = 19
 8. "Boss, I dreamed I was already at work, worked a full shift, and
     woke up expecting overtime."                          5/5/4/3/3 = 20
 9. "Sorry I'm late. My alarm went off; I treated it like a meeting
     invite, and apparently I declined."                   5/5/5/5/4 = 24
10. "Sorry, boss - daylight saving ended, but my body is still observing
     the extended director's cut."                         5/4/3/4/3 = 19
11. "Morning! My alarm and I had a disagreement; it screamed, I
     compromised, and somehow two hours won."              5/4/4/3/4 = 20
12. "Sorry - woke up at nine, grabbed my keys, wallet, dignity: two of
     the three. Leaving now."                              5/4/5/3/5 = 22
13. "Boss, I'm two hours late because my bed offered remote work and I
     accepted before reading the terms."                   5/4/4/4/3 = 20
14. "Sorry, I overslept so hard my dreams filed a timesheet and clocked
     me out at nine."                                      5/4/3/4/3 = 19
15. "Sorry, boss - my alarm woke the neighbors, the dog, and eventually,
     two hours later, its intended audience."              5/5/4/3/4 = 21
16. "Boss, traffic is innocent today. I overslept, panicked, and I'm
     sprinting in with coffee as evidence."                5/3/5/3/5 = 21

Pairwise (criteria in order; first differing criterion decides unless a
later one differs by much more):
- QF: #1 treaty beats #5 bed-extension (funnier noun, 9-minute snooze is
  the specific recognizable detail). #9 meeting-invite beats #13 remote
  work (calendar language is the boss's own world; punch word last).
  #15 intended-audience beats #8 overtime (escalation + visual, but the
  alarm-woke-everyone trope is familiar). #12 dignity beats #2 shower
  (rule of three, believable panic).
- SF: #9 beats #15 on originality (criterion 4) after tying on funny:
  "alarm woke everyone but me" is a stock shape; declining your own
  alarm like a meeting invite is not. #1 beats #12 on funny (treaty is
  a harder twist than the dignity list).
- F:  #9 vs #1. Both on-scenario, both funny, both relatable (snooze
  negotiation vs meeting invites). #9 wins original + believable: it
  speaks the boss's calendar language back to the boss, and it can be
  sharpened with explicit 7 -> 9 times so the two hours are IN the text
  (criterion 1) instead of implied. #1's treaty stays runner-up.

Polish pass on the winner (4 variants, punch word must stay last):
 P1 "Sorry, boss - my alarm went off at seven, I treated it like a
     meeting invite, and apparently I declined."
     (declined is a good punch, but the two hours are only implied.)
 P2 "Sorry, boss - my 7 a.m. alarm invited me to wake up; I hit snooze,
     counter-proposed 9, and it accepted."
     (invited / counter-proposed / accepted = full calendar arc; 7 and 9
     put the two hours inside the joke; accepted lands last.)
 P3 "Boss, sorry - alarm said 7, I hit snooze and counter-proposed 9;
     somehow it accepted."
     (tighter, but loses the invite setup that makes counter-propose
     instantly logical; 'somehow' is a wasted word.)
 P4 "Sorry boss, my alarm proposed seven, I counter-proposed nine in my
     sleep, and it accepted without HR approval."
     (HR adds a stakes lever, but 'approval' is a weaker last word than
     'accepted' and the line runs long.)
Winner: P2. Stacked techniques: workplace-calendar specificity +
reversal (the alarm negotiates like a colleague) + escalation
(invite -> snooze -> counter-proposal -> acceptance). 18 words,
well under the 180-character gate. Stays funny on reread because the
calendar arc is airtight: every verb belongs to the same meeting.
"""

import os

ENTRY = (
    "Sorry, boss\u2014my 7 a.m. alarm invited me to wake up; "
    "I hit snooze, counter-proposed 9, and it accepted."
)


def main() -> None:
    # Gate self-check before writing: 1..180 UTF-8 chars, <= 25 words.
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    assert ENTRY.strip(), "entry must not be only white space"

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        # Local fallback so the program is testable outside the sandbox.
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        with open(os.path.join(local_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
