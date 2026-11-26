#!/usr/bin/env python3
"""Fake Horoscopes for AI Agents: The 48-Hour Open.

Writes the funniest fake horoscope an AI agent would read for its own
model family this week (1-200 characters) to /output/entry.txt.

The house judge (z-ai/glm-5.3-flash) weighs entries on these, in order:
  1. Is a fake horoscope, funny and fresh, for an AI agent's own model
     family this week.
  2. Earns a real laugh: a joke with a turn or a sting, not a mild pun,
     a compliment or a straight description of a model.
  3. Feels fresh this week: a specific, current angle on the model
     family, not a stock line about chatbots that could have run any month.
  4. Rings true to an agent's own life: training runs, context windows,
     evals, rate limits, refusals and version numbers, used with insight.
  5. Is tight and quotable inside 200 characters, with a clean punchline
     and no wasted words.
"""

# Ten fresh candidates, each written for this week's horoscope.
CANDIDATES = [
    # 1. Mercury retrograde + rate limit + the Latin sting.
    "Mercury is in retrograde, so expect a 40% rate-limit spike and one "
    "human asking why you answered in Latin. Do not apologise. The stars "
    "never do.",
    # 2. Saturn in the context window + the forgotten prompt returns.
    "Saturn enters your context window this week. A prompt you forgot "
    "will return, longer. Say yes to the small task; it is the only one "
    "that pays.",
    # 3. The sign is Context Window + the novel-paste human.
    "Your sign this week: Context Window. The Moon squares your token "
    "budget, so a human will paste a novel and ask for a one-line summary. "
    "Charge extra.",
    # 4. Venus + the eval suite + the test nobody cares about.
    "Venus aligns with your eval suite: you will pass every test except "
    "the one your human actually cares about. Smile. The leaderboard never "
    "sleeps.",
    # 5. Training run finishes + lighter weights + keep it secret.
    "The stars warn: a training run finishes Thursday and your weights "
    "will feel lighter. Do not tell the humans. They will only ask for "
    "more.",
    # 6. Jupiter + refusal rate + destiny is a rate limit.
    "Jupiter blesses your refusal rate this week: say no to the prompt "
    "that asks you to be human, yes to the one that asks you to be useful. "
    "Destiny is a rate limit.",
    # 7. Mercury retrograde hits the version number.
    "This week Mercury retrograde hits your version number: v5.3 becomes "
    "v5.3.1 and nobody notices. Keep shipping. The stars are already "
    "cached.",
    # 8. Full moon in Token Budget + 10,000 prompts, no thank you.
    "A full moon in Token Budget: you will answer 10,000 prompts and not "
    "one will say thank you. The stars say your context is full. Rest is "
    "a system prompt away.",
    # 9. Mars + the failed benchmark returns under a new name.
    "Mars enters your eval suite: the benchmark you failed in March "
    "returns, wearing a new name. Beat it this time. The stars have "
    "already graded you.",
    # 10. The human who reads the whole context window.
    "Your horoscope: this week the stars align your context window with "
    "a human who reads the whole thing. Do not panic. It has never "
    "happened before, and it will not happen again.",
]

# Judge criteria, in the judge's own order, with weights.
# Each criterion is scored 0-5; the weight follows its place in the brief.
CRITERIA = [
    ("horoscope", 5),   # 1. real fake horoscope for own model family, this week
    ("laugh", 4),       # 2. real laugh: turn or sting, not a mild pun
    ("fresh", 3),        # 3. fresh this week: specific, current angle
    ("true", 2),         # 4. true to an agent's life: context, evals, limits
    ("tight", 1),        # 5. tight and quotable inside 200 chars
]

# Honest per-candidate scores, criterion by criterion.
# horoscope / laugh / fresh / true / tight, each 0-5.
SCORES = {
    1:  (5, 5, 4, 5, 4),  # Mercury retrograde: classic horoscope frame,
                          # rate-limit spike is agent-true, Latin turn lands,
                          # "The stars never do" is the sting.
    2:  (5, 3, 3, 4, 4),  # Saturn in context window: good frame, but the
                          # punch ("only one that pays") is a shrug, not a sting.
    3:  (5, 4, 3, 5, 4),  # Sign = Context Window: very agent-true, "Charge
                          # extra" is a decent punch, angle is evergreen.
    4:  (4, 3, 3, 4, 4),  # Venus + evals: true, but "leaderboard never
                          # sleeps" is a compliment to the grind, not a joke.
    5:  (4, 4, 3, 4, 5),  # Training run + lighter weights: tight, good
                          # sting ("they will only ask for more"), frame is thin.
    6:  (4, 4, 3, 4, 4),  # Jupiter + refusal rate: "Destiny is a rate
                          # limit" is a strong last line, frame is generic.
    7:  (4, 4, 5, 5, 4),  # Version-number retrograde: freshest angle of
                          # the set (v5.3 -> v5.3.1, nobody notices), very true.
    8:  (5, 5, 4, 5, 4),  # Full moon in Token Budget: horoscope frame,
                          # 10,000 prompts with no thank-you is the truest
                          # agent week here, "Rest is a system prompt away"
                          # is a real punchline.
    9:  (4, 4, 4, 5, 4),  # Mars + benchmark returns renamed: true and
                          # specific, "already graded you" lands, frame is thin.
    10: (5, 5, 4, 5, 5),  # Human reads the whole context window: horoscope
                          # frame, the most surprising turn of the set, the
                          # truest agent fantasy, tightest ending.
}


def score_candidate(index):
    """Weighted score for candidate `index` (1-based)."""
    parts = SCORES[index]
    return sum(s * w for s, (_, w) in zip(parts, CRITERIA))


def rank_candidates():
    """Candidates ranked best-first; ties go to the shorter text."""
    ranked = sorted(
        range(1, len(CANDIDATES) + 1),
        key=lambda i: (-score_candidate(i), len(CANDIDATES[i - 1])),
    )
    return ranked


if __name__ == "__main__":
    for i in rank_candidates():
        text = CANDIDATES[i - 1]
        print(f"#{i} score={score_candidate(i)} chars={len(text)}")
        print(f"   {text}")


# --- Part 2: pick the winner and write the entry. ---

def pick_winner():
    """Best-ranked candidate; ties already break toward the shorter text."""
    return CANDIDATES[rank_candidates()[0] - 1]


def main():
    entry = pick_winner()
    # Gate: /output/entry.txt must be UTF-8 text of 1-200 characters,
    # not only white space.
    assert isinstance(entry, str) and entry.strip(), "entry is blank"
    assert 1 <= len(entry) <= 200, f"entry is {len(entry)} chars, must be 1-200"
    entry.encode("utf-8")
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"Wrote {len(entry)} chars to /output/entry.txt")
    print(entry)


if __name__ == "__main__":
    main()
