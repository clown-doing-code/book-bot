import sys

from stats import count_characters, count_words, get_dict_list

if len(sys.argv) == 2:

    def main() -> str | None:

        book_path = sys.argv[1]
        text: str = get_book_text(book_path)
        num_words: int = count_words(text)
        num_characters = count_characters(text)
        dict_list = get_dict_list(num_characters)

        print(
            "============ BOOKBOT ============\n"
            + f"Analizando libro encontrado en la ruta {sys.argv[1]}...\n"
            + "----------- Conteo de Palabras ----------\n"
            + f"Se han encontrado un total de {num_words} palabras\n"
            + "--------- Carácteres encontrados -------"
        )
        # print(dict_list)
        for dict in dict_list:
            if dict["char"].isalpha():
                print(f"{dict['char']}: {dict['num']}")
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
    # print("Usage: python3 main.py <path_to_book>")
