def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda x: x["power"])


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda x: x["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda x: "* " + x + " *", spells))


def mage_stats(mages: list[dict]) -> dict:
    return {"max_power": max(mages, key=lambda x: x["power"]),
            "min_power": min(mages, key=lambda x: x["power"]),
            "avg_power": round(sum((list(mage["power"] for
                                         mage in mages))) / len(mages), 2)}


if __name__ == "__main__":
    artifacts = [{"name": "Fire Staff", "power": 92, "type": "staff"},
                 {"name": "Crystal Orb", "power": 83, "type": "catalyst"},
                 {"name": "Heal Staff", "power": 74, "type": "staff"},
                 {"name": "Ice Staff", "power": 92, "type": "wand"}]
    spells = ["fireball", "heal", "shield"]
    mages = [{"name": "Lillia", "power": 23, "element": "Love"},
             {"name": "Alice", "power": 105, "element": "Fire"},
             {"name": "Bob", "power": 93, "element": "Water"},
             {"name": "Charlie", "power": 159, "element": "Ice"}]
    print()
    print("Testing artifact sorter...")
    sorted_artifacts = artifact_sorter(artifacts)
    for artifact in sorted_artifacts:
        print(artifact)
    print()
    print("Testing spell transformer...")
    print(spell_transformer(spells))
    print()
    print("Testing power filter...")
    filtered_mages = power_filter(mages, 75)
    for mage in filtered_mages:
        print(mage)
    print()
    print("Testing mage stats...")
    stats = mage_stats(mages)
    for k, v in stats.items():
        print(k, v)
