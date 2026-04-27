from typing import Callable


class Grimoire:
    @staticmethod
    def heal(target: str, power: int) -> str:
        return f"Heal restores {power} HP to {target}!"

    @staticmethod
    def fireball(target: str, power: int) -> str:
        return f"Fireball hits {target} for {power} damage!"

    @staticmethod
    def haste(target: str, power: int) -> str:
        return f"Haste buffs {target}'s speed by {power} points!"

    @staticmethod
    def freeze(target: str, power: int) -> str:
        return f"Frozen {target} for {power} damage!"

    @staticmethod
    def water_jet(target: str, power: int) -> str:
        return f"Hit {target} with a stream of water for {power} damage!"


class Conditions:
    @staticmethod
    def heal_cond(target: str, power: int) -> bool:
        if target == "Corpse" or power < 3:
            return False
        return True

    @staticmethod
    def fire_cond(target: str, power: int) -> bool:
        if target == "Dragon" or power < 3:
            return False
        return True


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    return lambda x, y: (spell1(x, y), spell2(x, y))


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    return lambda x, y: base_spell(x, y * multiplier)


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    return (lambda x, y: "Spell Fizzled" if condition(x, y) is False
            else spell(x, y))


def spell_sequence(spells: list[Callable]) -> Callable:
    return lambda x, y: [cast(x, y) for cast in spells]


if __name__ == "__main__":
    grim = Grimoire
    cond = Conditions
    combined = spell_combiner(grim.heal, grim.haste)
    firaga = power_amplifier(grim.fireball, 3)
    heal_cond = conditional_caster(cond.heal_cond, grim.heal)
    fire_cond = conditional_caster(cond.fire_cond, grim.fireball)
    combo1 = spell_sequence([grim.water_jet, grim.freeze, grim.fireball])
    print()
    print("Testing spell combination...")
    print("Casting a combination of Heal and Haste:")
    print(combined("Ally Gunbreaker", 5))
    print()
    print("Testing spell amplifier...")
    print("Casting Firaga with 10 power:")
    print(firaga("Kobold Pickman", 10))
    print()
    print("Testing conditional spells...")
    print("Casting spells on invalid targets:")
    print(heal_cond("Corpse", 5))
    print(fire_cond("Dragon", 5))
    print("Casting spells with insufficiant power:")
    print(heal_cond("Ally Gunbreaker", 1))
    print(fire_cond("Kobold Pickman", 1))
    print("Casting spells correctly:")
    print(heal_cond("Ally Gunbreaker", 10))
    print(fire_cond("Kobold Pickman", 10))
    print()
    print("Testing spell sequence...")
    print("Casting freeze combo (Water Jet -> Freeze -> Fireball):")
    print(combo1("Omega", 7))
    print()
