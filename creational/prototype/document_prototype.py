from abc import ABC, abstractmethod
from typing import List


# Copyable interfeysi
class Copyable(ABC):
    @abstractmethod
    def clone(self):
        """Obyektning yangi (mustaqil) nusxasini qaytaradi."""
        pass



class Document(Copyable):
    def __init__(self, id: int, title: str, content: str,
                 author: str, tags: List[str]):
        self._id = id
        self._title = title
        self._content = content
        self._author = author
        self._tags = tags

    # DEEP COPY
    def clone(self):
        return Document(self._id, self._title, self._content,
                        self._author, list(self._tags))

    def shallow_clone(self):
        
        return Document(self._id, self._title, self._content,
                        self._author, self._tags)

    def get_id(self): return self._id
    def set_id(self, id): self._id = id

    def get_title(self): return self._title
    def set_title(self, title): self._title = title

    def get_content(self): return self._content
    def set_content(self, content): self._content = content

    def get_author(self): return self._author
    def set_author(self, author): self._author = author

    def get_tags(self): return self._tags
    def set_tags(self, tags): self._tags = tags

    def add_tag(self, tag): self._tags.append(tag)

    def __str__(self):
        return (f"Document{{id={self._id}, title='{self._title}', "
                f"content='{self._content}', author='{self._author}', "
                f"tags={self._tags}}}")


class DocumentFactory:
    def __init__(self, prototype: Document):
        self._prototype = prototype

    def set_prototype(self, prototype: Document):
        self._prototype = prototype

    def clone_document(self) -> Document:
        return self._prototype.clone()


def main():
    
    original = Document(1, "Hisobot", "Yillik hisobot matni",
                        "Ali", ["moliya", "yillik"])
    factory = DocumentFactory(original)

    doc1 = factory.clone_document()
    doc2 = factory.clone_document()

    print("Nusxalashdan keyin:")
    print("Original:", original)
    print("Doc 1   :", doc1)
    print("Doc 2   :", doc2)

    # Nusxalarning nomi, matni va teglarini o'zgartiramiz
    doc1.set_title("Moliya hisoboti")
    doc1.set_content("Moliyaviy ko'rsatkichlar")
    doc1.add_tag("yangi")

    doc2.set_title("Marketing hisoboti")
    doc2.set_content("Marketing natijalari")
    doc2.get_tags().clear()
    doc2.add_tag("marketing")

    print("\nO'zgartirishdan keyin:")
    print("Original:", original)
    print("Doc 1   :", doc1)
    print("Doc 2   :", doc2)

    print("\nTekshiruvlar:")
    print("original is doc1          :", original is doc1)
    print("original.tags is doc1.tags:", original.get_tags() is doc1.get_tags())
    print("Original o'zgarmadi       :",
          original.get_title() == "Hisobot"
          and original.get_content() == "Yillik hisobot matni"
          and original.get_tags() == ["moliya", "yillik"])

    # Shallow va Deep Copy farqi
    print("\n--- Shallow Copy (xato usul) ---")
    shallow = original.shallow_clone()
    shallow.add_tag("SHALLOW-TEG")
    print("Shallow nusxaga teg qo'shildi.")
    print("Original tags:", original.get_tags(), "<- original ham o'zgardi!")

    print("\n--- Deep Copy (to'g'ri usul) ---")
    original2 = Document(2, "Shartnoma", "Matn", "Vali", ["huquq"])
    deep = original2.clone()
    deep.add_tag("DEEP-TEG")
    print("Deep nusxaga teg qo'shildi.")
    print("Original tags:", original2.get_tags(), "<- original o'zgarmadi")


if __name__ == "__main__":
    main()
