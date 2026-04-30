from functools import wraps
from time import sleep
from typing import Callable
import random


class Spellbook:
    @staticmethod
    def crafter(name: str) -> Callable:
        def cast_name(spell: Callable) -> Callable:
            spell.__name__ = name
            return spell
        return cast_name

    @staticmethod
    def firaga() -> str:
        return "Firaga cast"

    @staticmethod
    def thundaga() -> str:
        return "Thundaga cast"

    @staticmethod
    def cure() -> str:
        return "Cure cast"

    @staticmethod
    def holy() -> str:
        return "Holy cast"


def spell_timer(func: Callable) -> Callable:
    @wraps(func)
    def wrapper() -> str:
        print(f"Casting {func.__name__}...")
        rand_time = round(random.random(), 3)
        sleep(rand_time)
        print(f"Spell completed in {rand_time} seconds")
        return f"Result: {func()}!"
    return wrapper


def power_validator(min_power: int) -> Callable:
    @wraps(min_power)
    def validate(spell: Callable, power: int) -> str:
        print(f"Casting {spell.__name__} using {power} power "
              f"(min: {min_power})...")
        print("Result:", end=" ")
        if power < min_power:
            return "Insufficient power for this spell."
        else:
            return f"{spell()} using {power} power!"
    return validate


def retry_spell(max_attempts: int) -> Callable:
    @wraps(max_attempts)
    def try_again(spell: Callable) -> str:
        attempt = 0
        while attempt <= max_attempts:
            try:
                attempt += 1
                if random.randint(1, 20) <= 15:
                    raise ValueError
                else:
                    return f"{spell()} in {attempt} attempts!"
            except ValueError:
                if attempt == max_attempts:
                    return ("Spell casting failed after "
                            f"{max_attempts} attempts")
                else:
                    print("Spell failed, retrying... (attempt "
                          f"{attempt}/{max_attempts})")
    return try_again


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) >= 3 and all(c.isalpha() or c.isspace()
                                  for c in name):
            return True
        return False

    def cast_spell(self, spell_name: str, power: int) -> None:
        guild_validation = power_validator(15)

        @spells.crafter(spell_name)
        def custom_spell() -> str:
            return f"{spell_name.title()} cast"
        print(guild_validation(custom_spell, power))


if __name__ == "__main__":
    print()
    spells = Spellbook
    cast = spell_timer(spells.firaga)
    validator = power_validator(10)
    do_it_again = retry_spell(5)
    quandrix = MageGuild()
    print("Testing Spell Timer...")
    print(cast())
    print()
    print("Testing Power Validator...")
    print(validator(spells.thundaga, 42))
    print(validator(spells.thundaga, 9))
    print()
    print("Testing Retry Spell...")
    print(do_it_again(spells.cure))
    print()
    print("Testing MageGuild spell casting...")
    quandrix.cast_spell("quandrix charm", 42)
    quandrix.cast_spell("quandrix charm", 9)
    print()
