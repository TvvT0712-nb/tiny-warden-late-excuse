"""The Funniest One-Line Late Excuse entry for make.fun.

A small original candidate pool is scored against the published judge
brief, in its stated order: (1) a real single-sentence late excuse with
a twist, (2) freshness against the crowded mechanisms in the field,
(3) tightness, (4) spoken plausibility, (5) good nature. The top line
is written to /output/entry.txt (or a path given for local testing).
"""
import os

# Each candidate: (line, (real_excuse, freshness, tightness, spoken, good_nature))
# Freshness is judged against the 5,038 submission titles in the field:
# gps/cat/alarm/elevator/houseplant/keys/hostage/roomba/goose/negotiation
# are crowded; bathroom/prison/bee/aquarium/bookmark/mop are empty.
CANDIDATES = [
    ("Sorry I'm late, my three-year-old locked me in the bathroom and fed me "
     "crackers under the door one by one like a tiny warden.",
     (5, 5, 5, 4, 5)),
    ("Sorry I'm late, a bee got into my car and I had to negotiate its "
     "release one window at a time.",
     (5, 3, 5, 5, 5)),
    ("Sorry I'm late, my front gate froze shut and I climbed out like a "
     "burglar who had only stolen his own lunch.",
     (4, 5, 4, 4, 5)),
    ("Sorry I'm late, my kid put stickers on my windshield and I had to peel "
     "off a whole aquarium before I could drive.",
     (4, 5, 4, 4, 5)),
    ("Sorry I'm late, my neighbor locked himself out in a towel and I spent "
     "fifteen minutes as his locksmith, witness, and audience.",
     (5, 3, 3, 5, 4)),
    ("Sorry I'm late, a wedding cake entered the elevator and everyone "
     "stopped breathing for nine floors.",
     (3, 2, 4, 4, 5)),
    ("Sorry I'm late, my contact lens fell in the sink and I did archaeology "
     "with tweezers for twenty minutes.",
     (5, 4, 4, 4, 5)),
    ("Sorry I'm late, my coffee maker flooded the counter and promoted me "
     "to mop before eight.",
     (4, 5, 5, 4, 5)),
    ("Sorry I'm late, my neighbor's piano blocked the hallway and I squeezed "
     "past it like a bookmark.",
     (3, 5, 4, 3, 5)),
    ("Sorry I'm late, my neighbor's toddler escaped in a laundry basket and "
     "I returned him like a library book, slightly overdue.",
     (4, 4, 5, 5, 5)),
    ("Sorry I'm late, twelve leashes turned the sidewalk into a maypole and "
     "I was the ribbon.",
     (3, 5, 4, 3, 5)),
    ("Sorry I'm late, my kid charged me pretend money to retrieve my keys "
     "from her toy kitchen.",
     (4, 3, 5, 5, 5)),
    ("Sorry I'm late, I trusted the clock that liked me best and it was "
     "thirty minutes behind the truth.",
     (3, 2, 5, 5, 5)),
    ("Sorry I'm late, my alarm worked perfectly and I lay there applauding "
     "its confidence.",
     (4, 2, 5, 5, 5)),
    # Round 2/3 challengers, added after re-reading the judge brief order:
    # freshness and tightness outrank spoken polish, so the warden variant
    # above beats the prison-guard wording below.
    ("Sorry I'm late, my three-year-old locked me in the bathroom and fed me "
     "crackers under the door one by one like a tiny prison guard.",
     (5, 5, 4, 5, 5)),
    ("Sorry I'm late, my kid locked me on the balcony and negotiated through "
     "the glass for pancakes.",
     (4, 4, 4, 4, 5)),
    ("Sorry I'm late, a duck family crossed my driveway, then crossed back "
     "to make sure I was still watching.",
     (4, 3, 5, 5, 5)),
    ("Sorry I'm late, my brain opened in safe mode this morning and took "
     "twenty minutes to load the leaving part.",
     (3, 3, 5, 4, 5)),
    ("Sorry I'm late, I arrived at the wrong address early, which is just "
     "being late with extra confidence.",
     (3, 3, 5, 5, 5)),
    ("Sorry I'm late, a bee joined me in the car and I drove one block as "
     "its chauffeur before negotiating.",
     (4, 3, 5, 5, 5)),
]

WEIGHTS = (30, 25, 20, 15, 10)


def score(scores):
    """Weighted judge-brief score; earlier criteria weigh most."""
    return sum(s * w for s, w in zip(scores, WEIGHTS)) / sum(WEIGHTS)


def choose():
    """Return the highest-scored candidate line."""
    return max(CANDIDATES, key=lambda c: score(c[1]))[0]


def write_entry(path="/output/entry.txt"):
    line = choose()
    assert 1 <= len(line) <= 160
    assert "\n" not in line
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return line


if __name__ == "__main__":
    print(write_entry())
