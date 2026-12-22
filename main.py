# SPDX-License-Identifier: MIT
import os

# Golden Gift-Pair Decigram: 102g, 18.4g fragrance + 83.6g alcohol.
# Vanilla heaviest 3.8g, bergamot smallest 0.1g. Ckpts 6.9/12.0/18.4.
RECIPE = (
    "Golden Gift-Pair Decigram, a J'adore-inspired perfume "
    "for one 102g bottle to split as two gifts, cosmetic-grade "
    "oils only, never food extracts. Weigh on a 0.1g scale "
    "into 83.6g perfumer's alcohol, base first: vanilla 3.8g, "
    "musk 1.8g, cedar 0.9g, blackberry 0.4g; checkpoint 6.9g, "
    "reweigh if it misses. Heart next: jasmine 2.2g, rose "
    "1.3g, lily-of-the-valley 0.5g, tuberose 0.4g, freesia "
    "0.3g, plum 0.2g, orchid 0.1g, violet 0.1g; checkpoint "
    "12.0g. Top last: pear 2.6g, magnolia 1.3g, melon 0.9g, "
    "peach 0.8g, mandarin 0.7g, bergamot 0.1g, smallest "
    "because it shouts; checkpoint 18.4g. If any supplier "
    "IFRA limit is lower, cut that note to the limit and top "
    "up alcohol. Shake daily week one, cure cool dark 28 "
    "days; paper-test day 7 and 21, pear first, jasmine-rose "
    "heart, vanilla-musk trail; if sharp, rest seven more "
    "days before splitting. Patch test inner forearm 24 "
    "hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
