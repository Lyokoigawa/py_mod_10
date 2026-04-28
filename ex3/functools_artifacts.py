from typing import Callable, Any
import functools
import operator


def enchanter(power: int, element: str, target: str) -> str:
    return f"{element} {target} | {power} Power"


def spell_reducer(spells: list[int], operation: str) -> int:
    valid_ops = {"add": operator.add, "mul": operator.mul,
                 "max": max, "min": min}
    try:
        if len(spells) == 0:
            return 0
        return functools.reduce(lambda x, y: valid_ops[operation](x, y),
                                spells)
    except KeyError:
        print("Error - Unknown operation. Valid operations: "
              f"{list(valid_ops.keys())}")
        return


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    dark_enchanter = functools.partial(base_enchantment, 60, "Dark")
    fire_enchanter = functools.partial(base_enchantment, 55, "fire")
    ice_enchanter = functools.partial(base_enchantment, 65, "ice")
    return {"dark": dark_enchanter,
            "fire": fire_enchanter,
            "ice": ice_enchanter}


@functools.lru_cache
def memoized_fibonacci(n: int) -> int:
    if n < 0:
        print("Value must be a positive number")
        return
    elif n < 2:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    @functools.singledispatch
    def cast(spell: Any) -> str:
        return "Error - Unknown spell type!"

    @cast.register
    def _damage(spell: int) -> str:
        return f"Damage spell: {spell} damage"

    @cast.register
    def _enchant(spell: str) -> str:
        return f"Enchantment spell: {spell}"

    @cast.register
    def _multicast(spell: list) -> str:
        return f"Multi-Cast: {len(spell)} - {spell}"

    return cast


if __name__ == "__main__":
    spell_powers = [10, 40, 20, 30]
    enchant = partial_enchanter(enchanter)
    cast = spell_dispatcher()
    print()
    print("Testing Spell Reducer...")
    print("Add:", spell_reducer(spell_powers, "add"))
    print("Multiply:", spell_reducer(spell_powers, "mul"))
    print("Max:", spell_reducer(spell_powers, "max"))
    print("Min:", spell_reducer(spell_powers, "min"))
    print("Invalid:", spell_reducer(spell_powers, "banana"))
    print("Empty:", spell_reducer([], "add"))
    print()
    print("Testing Partial Enchanter...")
    print("Testing parameters: ('37', 'Light', 'Wand')")
    print("Base function:", enchanter(37, "Light", "Wand"))
    print("Dark enchantment:", enchant["dark"]("Wand"))
    print("Fire enchantment:", enchant["fire"]("Wand"))
    print("Ice enchantment:", enchant["ice"]("Wand"))
    print()
    print("Testing Memoized Fibonacci...")
    print("Fib(0):", memoized_fibonacci(0))
    print("Fib(1):", memoized_fibonacci(1))
    print("Fib(10):", memoized_fibonacci(10))
    print("Fib(15):", memoized_fibonacci(15))
    print(memoized_fibonacci.cache_info())
    print()
    print("Testing Spell Dispatcher...")
    print(cast(42))
    print(cast("Heal"))
    print(cast(["Firaga", "Thundaga", "Blizzaga"]))
    print(cast(None))
    print()
