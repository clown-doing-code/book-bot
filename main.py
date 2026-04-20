import sys

from stats import count_characters, count_words, get_dict_list

if len(sys.argv) == 2:

    def main():

        book_path = sys.argv[1]
        text = get_book_text(book_path)
        num_words = count_words(text)
        num_characters = count_characters(text)
        dict_list = get_dict_list(num_characters)

        print(
            "============ BOOKBOT ============\n"
            + f"Analyzing book found at {sys.argv[1]}...\n"
            + "----------- Word Count ----------\n"
            + f"Found {num_words} total words\n"
            + "--------- Character Count -------"
        )
        # print(dict_list)
        for dict in dict_list:
            if dict["char"].isalpha():
                print(f"{dict['char']}: {dict['num']}")
        print("============= END ===============")

    def get_book_text(path):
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
