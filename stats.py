def count_words(text: str) -> int:
    num_words: list = []
    words: list[str] = text.split()
    for word in words:
        if word:
            num_words.append(word)

    return len(num_words)


def count_characters(text: str) -> dict[str, int]:
    # Empty dictionary
    characters_dict: dict[str, int] = {}

    # Turn the text into lowercase
    characters: str = text.lower()

    # Initiate a for loop to iterate through all the characters of the text
    for character in characters:
        # Conditional to check if the character exists in the empty dictionary
        if character in characters_dict:
            # If if does, increment the count of the character to 1
            characters_dict[character] += 1
        else:
            # If the character doesn't exist, the count remains 1
            characters_dict[character] = 1

    return characters_dict


# Receive a dictionary as a parameter
def get_dict_list(characters_dict: dict[str, int]) -> list[dict[str, str]]:

    # Initiate an empty list
    dict_list: list = []

    # Iterate over the dictionary
    for char in characters_dict:
        # Initiate an empty dictionary
        empty_dict = {}
        # Assign characters to "char" key
        empty_dict["char"] = char
        # Assign characters to "num" key
        empty_dict["num"] = characters_dict[char]
        # Add the dictionary to the dictionary list
        dict_list.append(empty_dict)
        # Sort the dictionary using "num" to get greateast to least
        dict_list.sort(reverse=True, key=sorting_helper)

    return dict_list


# Helpin function to the the the "num" key from a dictionary
def sorting_helper(characters_dict: dict[str, int]) -> int:
    return characters_dict["num"]


def chars_dict_to_sorted_list(char_dict: dict[str, int]) -> list[tuple[str, int]]:
    new_char_list: list[tuple[str, int]] = []

    for char in char_dict:
        new_char_list.append((char, char_dict[char]))

    return sorted(new_char_list, key=sort_on, reverse=True)


def sort_on(characters: tuple[str, int]) -> int:
    char, count = characters
    return count
