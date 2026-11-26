from abc import ABC, abstractmethod



class Copyable(ABC):
    @abstractmethod
    def clone(self):
        """Obyektning yangi nusxasini qaytaradi."""
        pass


class GameCharacter(Copyable):
    def __init__(self, id: int, name: str, level: int, weapon: str):
        self._id = id
        self._name = name
        self._level = level
        self._weapon = weapon

    def clone(self):

        return GameCharacter(self._id, self._name, self._level, self._weapon)


    def get_id(self) -> int:
        return self._id

    def set_id(self, id: int):
        self._id = id

    def get_name(self) -> str:
        return self._name

    def set_name(self, name: str):
        self._name = name

    def get_level(self) -> int:
        return self._level

    def set_level(self, level: int):
        self._level = level

    def get_weapon(self) -> str:
        return self._weapon

    def set_weapon(self, weapon: str):
        self._weapon = weapon

    def __str__(self) -> str:
        return (f"GameCharacter{{id={self._id}, name='{self._name}', "
                f"level={self._level}, weapon='{self._weapon}'}}")



class CharacterFactory:
    def __init__(self, character: GameCharacter):
        self._character = character

    def set_character(self, character: GameCharacter):
        self._character = character

    def clone_character(self) -> GameCharacter:
        return self._character.clone()



class GameRunner:
    @staticmethod
    def main():
        # 1. Bitta qahramon yaratamiz
        original = GameCharacter(1, "Arthur", 10, "Sword")

        # 2. Uni factory ga uzatamiz
        factory = CharacterFactory(original)

        # 3. Prototipdan ikkita nusxa olamiz
        clone1 = factory.clone_character()
        clone2 = factory.clone_character()

        print("Nusxalash zahotidan keyin:")
        print("Original:", original)
        print("Clone 1 :", clone1)
        print("Clone 2 :", clone2)

        # 4. Nusxalarni o'zgartiramiz
        clone1.set_name("Lancelot")
        clone1.set_level(15)
        clone1.set_weapon("Spear")

        clone2.set_name("Merlin")
        clone2.set_level(20)
        clone2.set_weapon("Magic Staff")

        print("\nNusxalar o'zgartirilgandan keyin:")
        print("Original:", original)
        print("Clone 1 :", clone1)
        print("Clone 2 :", clone2)

        # 5. Original o'zgarmaganini tekshirish
        print("\nTekshiruvlar:")
        print("original is clone1 :", original is clone1)   # False
        print("original is clone2 :", original is clone2)   # False
        print("clone1 is clone2   :", clone1 is clone2)     # False
        unchanged = (original.get_name() == "Arthur"
                     and original.get_level() == 10
                     and original.get_weapon() == "Sword")
        print("Original o'zgarmadi:", unchanged)

        # Prototipni almashtirish (
        factory.set_character(clone2)
        clone3 = factory.clone_character()
        print("\nYangi prototipdan (Merlin) nusxa:", clone3)
        print("clone2 is clone3   :", clone2 is clone3)


if __name__ == "__main__":
    GameRunner.main()
