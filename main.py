import sys

from stats import (
    chars_dict_to_sorted_list,
    count_characters,
    count_words,
    get_dict_list,
)

if len(sys.argv) == 2:

    def main() -> str | None:

        book_path = sys.argv[1]
        text: str = get_book_text(book_path)
        num_words: int = count_words(text)
        num_characters: dict[str, int] = count_characters(text)
        # dict_list: list[dict[str, str]] = get_dict_list(num_characters)
        char_tuple_list: list[tuple[str, int]] = chars_dict_to_sorted_list(
            num_characters
        )

        print(
            "============ BOOKBOT ============\n"
            + f"Analizando libro encontrado en la ruta {sys.argv[1]}...\n"
            + "----------- Conteo de Palabras ----------\n"
            + f"Se han encontrado un total de {num_words} palabras\n"
            + "--------- Carácteres encontrados -------"
        )
        for tuple_item in char_tuple_list:
            if tuple_item[0].isalpha():
                print(tuple_item)
        print("============= FIN ===============")

    def get_book_text(path: str) -> str:
        with open(path) as f:
            file_content = f.read()

        return file_content

    main()
else:
    print(
        "Uso: python3 main.py <ruta_del_libro>\nDebes especificar la ruta del libro que deseas analizar"
    )
    sys.exit(1)
