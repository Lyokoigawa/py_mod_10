from functools import wraps
from time import sleep
from typing import Callable
import random


class Spellbook:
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


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        pass

    def cast_spell(self, spell_name: str, power: int) -> str:
        pass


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
    @wraps(func)
    def validate(power: int) -> str:
        if power < min_power:
            return "Insufficient power for this spell."
        else:
            return func()
    return validate


def retry_spell(max_attempts: int) -> Callable:
    pass


if __name__ == "__main__":
    print()
    cast = spell_timer(Spellbook.firaga)
    print(cast())
    print()
