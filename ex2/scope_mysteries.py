from typing import Callable, Any


def mage_counter() -> Callable:
    count = 0

    def counter() -> int:
        nonlocal count
        count += 1
        return count
    return counter


def spell_accumulator(initial_power: int) -> Callable:
    total_power = initial_power

    def accumulate(added_power: int) -> int:
        nonlocal total_power
        total_power += added_power
        return total_power
    return accumulate


def enchantment_factory(enchantment_type: str) -> Callable:
    def enchant(item: str) -> str:
        return enchantment_type + " " + item
    return enchant


def memory_vault() -> dict[str, Callable]:
    memory = {}

    def store(key: str, value: Any) -> None:
        nonlocal memory
        memory.update({key: value})

    def recall(key: str) -> Any:
        nonlocal memory
        try:
            return memory[key]
        except KeyError:
            return "Memory not found"
    return {"store": store, "recall": recall}


if __name__ == "__main__":
    counter1 = mage_counter()
    counter2 = mage_counter()
    accumulator1 = spell_accumulator(100)
    accumulator2 = spell_accumulator(100)
    enchantment_scroll1 = enchantment_factory("Fire Aspect")
    enchantment_scroll2 = enchantment_factory("Mending")
    memory1 = memory_vault()
    memory2 = memory_vault()
    print()
    print("Testing mage counters...")
    print("counter1 call 1:", counter1())
    print("counter1 call 2:", counter1())
    print("counter2 call 1:", counter2())
    print()
    print("Testing spell accumulators...")
    print(f"accumulator1 base value: {accumulator1(0)}")
    print(f"adding 20: new total: {accumulator1(20)}")
    print(f"adding 30: new total: {accumulator1(30)}")
    print(f"accumulator2 base value: {accumulator2(0)}")
    print(f"adding -25: new total: {accumulator2(-25)}")
    print()
    print("Testing enchantment factories...")
    print(enchantment_scroll1("Sword"))
    print(enchantment_scroll2("Elytra"))
    print()
    print("Testing memory vaults...")
    print("Storing 'secret' = 42 in memory vault 1")
    memory1["store"]("secret", 42)
    print("Recalling 'secret' from memory vault 1:",
          memory1["recall"]("secret"))
    print("Recalling 'secret' from memory vault 2:",
          memory2["recall"]("secret"))
    print()
