# stem-projects

Small programs for learning and demonstrating programming concepts.

For use by the Camp Sequassen 2024 (and beyond) STEM and Trades Program.

## What's in here

```
stem-projects/
├── Python/
│   ├── tempconvert.py
│   ├── simplelibs.py
│   └── madlibs.py
└── Web/
    └── stemandtradessite/
        └── index.html
```

New to programming? Read the Python programs in the order listed below. Each one builds on the ideas in the one before it.

## Python

Programs that run in a terminal. They ask you questions, then use your answers.

| File | What it does | What you'll learn |
| --- | --- | --- |
| [`tempconvert.py`](Python/tempconvert.py) | Converts a temperature from Fahrenheit to Celsius, then comments on the weather. | Variables, `input()` and `print()`, turning text into a number with `int()`, math, `if` / `elif` / `else` |
| [`simplelibs.py`](Python/simplelibs.py) | A short Mad Libs game that puts your words into one story. | Using several variables together, comparing text with `==` |
| [`madlibs.py`](Python/madlibs.py) | A bigger Mad Libs game with a menu of stories. Comments in the code explain each new idea. | Functions, lists and indexes, `for` loops, filling in text with `.format()` |

**`madlibs.py` is unfinished:** the menu shows three stories, but only the first has any text, and it's a placeholder. Choosing 2 or 3 causes an error after you answer the questions. For a challenge, try writing the missing stories in the `storyBodies` list!

### Running a Python program

1. Install [Python 3](https://www.python.org/downloads/).
2. Open a terminal in the `stem-projects` folder.
3. Run the program you want:

   ```
   python Python/tempconvert.py
   ```

   If `python` isn't found, try `python3` (Mac and Linux) or `py` (Windows).

`tempconvert.py` only accepts whole numbers, so enter `72` rather than `72.5`.

## Web

Web pages that open in a browser. Each site has its own folder.

| Folder | What it is | What you'll learn |
| --- | --- | --- |
| [`stemandtradessite`](Web/stemandtradessite) | A one-page site about the STEM & Trades area, listing its merit badges and activities. | Basic HTML: headings (`<h1>`, `<h2>`), paragraphs (`<p>`), and lists (`<ul>`, `<li>`) |

### Viewing the web page

Double-click `index.html` to open it in your browser. To see the code behind it, open the same file in a text editor. Try changing some text, saving, and refreshing the page.

## License

This project uses the [MIT License](LICENSE), so you're free to use, change, and share the code.
