# Algorithms Practice

This repo is about practice exercises from my algorithms study. The repo is made of exercises, and each exercise follows the 5-step method. The five steps are: understanding a problem, making examples from it, writing the steps in plain English, coding it and testing it.

## What's Inside

| File | What it does | Big-O |
|---|---|---|
| `counting.py` | Counting the number of times a particular date is in a list | O(n) |
| `duplicates.py` | the first uses the loop inside of loop to find duplicates and the second uses a notepad (set()) to find duplicates | O(n²) and O(n) |
| `tally.py` | This file is made up of count_all function which counts every date with a dictionary and busiest_date function which finds the date with the highest count | O(n) |
| `search.py` | This file finds a target in a sorted list  | O(log n) |
| `sorting.py` | It is all about selection sort. it compares items one after the other, finds the smallest item and swaps the positions | O(n²) |
| `repeats.py` | This file uses the notepad to find the first repeated name in a list | O(n) |

## How to Run the Tests

These tests use pytest. You install pytest one and run the test using `python -m pytest -v`

```bash
python -m pip install pytest
python -m pytest -v
```

You should see: 45 passed 

## What I Practised

- The 5-step method - This includes understanding a problem, giving 2 or more examples by hand, explain the steps in plain English, code and testing it.  
- The different Big-O operations - Saw the difference among O(1), O(n), O(n²) and O(log n)
- Set as a notepad - Creating a notepad with set to check for duplicates. 
- Sorting a list - Looping through a list, comparing items, swapping positions and sorting from the smallest
- Smoke-alarm checks on tests - Breaking the code on purpose to make sure the test fails
- Dictionary as a tally sheet - Creating a sheet that counts each date with the number of times it appeard
- Binary search - Halving list of sorted items to find the target
- Positions versus values - Became acquainted with the differences and how to work through positions and values in a list. I learnt to ask: "is this a seat number, or who sits there?"

## Author

Chiagozie