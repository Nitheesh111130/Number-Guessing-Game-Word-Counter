# Number Guessing Game & Word Counter

A beginner-friendly terminal application written in Python that combines two useful practice programs into one simple menu-driven project: a **Number Guessing Game** and a **Word Counter**.

## Features

### 1. Number Guessing Game
- Generates a random secret number between 1 and 100 using `random.randint()`.
- Allows up to 7 valid attempts per round.
- Displays `Too High!`, `Too Low!`, or `Correct!` after each valid guess.
- Validates user input so non-numeric entries and out-of-range numbers do not crash the program and do not count as attempts.
- Shows remaining attempts after every wrong valid guess.
- Tracks score starting at 100, deducting 10 points per wrong valid guess (minimum score: 0).
- Keeps track of the best score during the current session.
- Includes a play again option before returning to the main menu.

### 2. Word Counter
- Reads text from `sample.txt` using `with open(..., encoding="utf-8")`.
- Converts all text to lowercase so uppercase and lowercase words are counted together.
- Removes punctuation using `str.translate()` and `string.punctuation`.
- Splits the text into words and counts frequencies using `collections.Counter`.
- Displays the total word count and unique word count.
- Displays the top 10 most common words in a neatly aligned table.
- Handles missing files (`FileNotFoundError`), empty files, and punctuation-only files gracefully.

### 3. Main Menu
- Connects both features in a single loop-based terminal menu.
- Returns to the main menu after each feature finishes.
- Handles invalid menu choices without crashing.

## Technologies Used

- Python 3
- Standard Library Modules:
  - `random` (generate random secret numbers)
  - `string` (punctuation list for cleaning text)
  - `collections.Counter` (count word frequencies)

No external packages are required.

## Folder Structure

```text
Number-Guessing-Game-Word-Counter/
│
├── main.py
├── sample.txt
├── README.md
└── screenshots/
    ├── game_output.png
    └── word_counter.png
```

## Installation and Execution Steps

1. Make sure Python 3 is installed on your computer:
   ```bash
   python --version
   ```
2. Open a terminal or command prompt and navigate to the project folder:
   ```bash
   cd Number-Guessing-Game-Word-Counter
   ```
3. Ensure `sample.txt` is inside the same folder as `main.py`.
4. Run the application:
   ```bash
   python main.py
   ```
5. Choose option `1` for the Number Guessing Game, option `2` for the Word Counter, or option `3` to Exit.

## Game Scoring Rules

- Starting score for each round: **100 points**
- Wrong valid guess penalty: **-10 points**
- Minimum possible score: **0 points**
- Invalid inputs (text, decimals, or numbers outside 1–100): **0 penalty, no attempt used**
- Maximum valid attempts per round: **7**
- Best score: Highest score achieved during the current session

| Result | Score |
| :--- | :---: |
| Correct on 1st attempt | 100 |
| Correct on 2nd attempt | 90 |
| Correct on 3rd attempt | 80 |
| Correct on 4th attempt | 70 |
| Correct on 5th attempt | 60 |
| Correct on 6th attempt | 50 |
| Correct on 7th attempt | 40 |
| All 7 attempts used (wrong) | 30 |

## Example Output

### Number Guessing Game

```text
========================================
     NUMBER GUESSING GAME & WORD COUNTER
========================================

1. Number Guessing Game
2. Word Counter
3. Exit

Enter your choice: 1

----------------------------------------
          NUMBER GUESSING GAME
----------------------------------------
I have picked a number between 1 and 100.
You have 7 attempts to guess it.
Starting Score: 100 (minus 10 per wrong guess)

Enter your guess (1-100): 50
Too Low!
Remaining attempts: 6

Enter your guess (1-100): abc
Invalid input! Please enter a whole number.
Enter your guess (1-100): 75
Too High!
Remaining attempts: 5

Enter your guess (1-100): 60
Too High!
Remaining attempts: 4

Enter your guess (1-100): 58
Correct! You guessed the number in 4 attempts.
Final Score: 70
Best Score (this session): 70

Do you want to play again? (yes/no): no

Returning to the main menu...
```

### Word Counter

```text
========================================
     NUMBER GUESSING GAME & WORD COUNTER
========================================

1. Number Guessing Game
2. Word Counter
3. Exit

Enter your choice: 2

----------------------------------------
              WORD COUNTER
----------------------------------------
File analyzed     : sample.txt
Total word count  : 118
Unique word count : 73

Top 10 Most Common Words:
--------------------------
Rank  Word           Count
--------------------------
1     python             6
2     and                6
3     a                  5
4     code               5
5     with               4
6     programming        3
7     small              3
8     is                 2
9     simple             2
10    learning           2
--------------------------
```

## Screenshots

- [Number Guessing Game Output](screenshots/game_output.png)
- [Word Counter Output](screenshots/word_counter.png)

## Author

Nitheesh
