import sys


class Book:
    def __init__(
        self,
        name: str,
        path: str,
    ) -> None:
        self.__name = name
        self.__path = path
        self.__char_dict = {}
        self.__char_list = []

    def __get_book_text(self) -> str:
        with open(self.__path) as f:
            return f.read()

    def __count_words(self) -> int:

        return len(self.__get_book_text().split())

    def __count_characters(self) -> dict[str, int]:
        for character in self.__get_book_text().lower():
            if character in self.__char_dict:
                self.__char_dict[character] += 1
            else:
                self.__char_dict[character] = 1

        return self.__char_dict

    def __chars_dict_to_sorted_list(self) -> list[tuple[str, int]]:
        for char in self.__count_characters():
            self.__char_list.append((char, self.__char_dict[char]))

        return sorted(self.__char_list, reverse=False)

    def __str__(self) -> str:

        chars = ""

        for char, count in self.__chars_dict_to_sorted_list():
            if char.isalpha():
                chars += f"{char}: {count}\n"

        message: str = (
            "============ BOOKBOT ============\n"
            + f"Analizando {self.__name} encontrado en la ruta {self.__path}...\n"
            + "----------- Conteo de Palabras ----------\n"
            + f"Se han encontrado un total de {self.__count_words()} palabras\n"
            + "--------- Carácteres encontrados -------\n"
            + chars
            + "============= FIN ==============="
        )

        return message


if len(sys.argv) == 3:
    print(Book(sys.argv[1], sys.argv[2]))
else:
    print(
        "Uso: python3 main.py <nombre_del_libro> <ruta_del_libro>\nDebes especificar la ruta del libro que deseas analizar"
    )
    sys.exit(1)
