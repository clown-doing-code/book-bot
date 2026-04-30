# BookBot

A command-line text analysis tool that counts words and character frequencies in text files.

BookBot is my first [Boot.dev](https://www.boot.dev) project.

## Features

- **Word Count:** Counts the total number of words in a text file
- **Character Frequency:** Analyzes character frequency (case-insensitive), displaying only alphabetical characters sorted by occurrence

## Requirements

- Python 3.x

## Usage

```bash
python3 main.py <path_to_book>
```

### Example

```bash
python3 main.py books/mobydick.txt
```

### Output

```
============ BOOKBOT ============
Analizando libro encontrado en la ruta books/mobydick.txt...
----------- Conteo de Palabras ----------
Se han encontrado un total de 215832 palabras
--------- Carácteres encontrados -------
a: 87032
b: 16892
c: 23687
...
============= END ===============
```

## Project Structure

```
book-bot/
├── main.py       # Entry point and CLI handling
├── stats.py      # Statistical analysis functions
├── books/        # Sample text files
│   ├── prideandprejudice.txt
│   ├── mobydick.txt
│   └── frankenstein.txt
└── README.md
```

## How It Works

1. **main.py** reads the file path from command line arguments
2. **stats.py** provides three key functions:
   - `count_words(text)` - Splits text and counts non-empty words
   - `count_characters(text)` - Returns dictionary of character frequencies (lowercase)
   - `get_dict_list(characters_dict)` - Converts to sorted list by frequency (descending)
3. Results are printed to console with Spanish-formatted output
