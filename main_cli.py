from pathlib import Path
import tomllib
import random

data = None
with open(Path("content/message_parts.toml"), "rb") as f:
    data = tomllib.load(f)


templates = data["templates"]
conjunctions = data["conjunctions"]
enemies = data["enemies"]
people = data["people"]
things = data["things"]
battle_tactics = data["battle_tactics"]
actions = data["actions"]
situations = data["situations"]
places = data["places"]
directions = data["directions"]
affinities = data["affinities"]
concepts = data["concepts"]
phrases = data["phrases"]

all_words = [
    *enemies,
    *people,
    *things,
    *battle_tactics,
    *actions,
    *situations,
    *places,
    *directions,
    *affinities,
    *concepts,
    *phrases,
]


def create_message(
    template_1: str,
    word_1: str,
    conjunction: str = None,
    template_2: str = None,
    word_2: str = None,
) -> str:
    part_1 = template_1.replace(
        "_",
        word_1,
    )

    part_2 = ""
    if conjunction is not None and template_2 is not None and word_2 is not None:
        part_2 = " " + conjunction + " " + template_2.replace("_", word_2)

    return part_1 + part_2


msg = create_message(
    template_1=random.choice(templates),
    word_1=random.choice(all_words),
    conjunction=random.choice([None, None, None, *conjunctions]),
    template_2=random.choice(templates),
    word_2=random.choice(all_words),
)

print()
print(msg)
print()
