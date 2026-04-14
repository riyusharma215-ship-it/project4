Markdown
# Data Analyzer and Transformer

A menu-driven Python application designed to manipulate, analyze, and transform 1D list data. This project demonstrates core programming concepts including recursion, lambda functions, and flexible argument handling.

## Features

- **Data Input:** Accepts a 1D array of numbers from the user.
- **Statistical Analysis:** - Built-in summary stats (Min, Max, Average).
    - Detailed reporting using multiple return values and keyword arguments.
- **Data Transformation:**
    - **Filtering:** Uses lambda functions to filter data based on a user-defined threshold.
    - **Sorting:** Offers both ascending and descending sorting options.
- **Advanced Calculations:** Recursive implementation of factorial calculations.

## Technical Concepts Demonstrated

- **Recursion:** Used in `calculate_factorial` to compute results by calling the function within itself.
- **Lambda & Filter Functions:** Utilized in `filter_data_lambda` for efficient, inline data processing.
- **Variable-length Arguments:** `print_metadata` uses `*args` and `**kwargs` to display dataset characteristics dynamically.
- **Error Handling:** Implements `try-except` blocks to manage invalid numerical inputs during data entry.

## Usage

1. **Run the program:**
   ```bash
   python project4.py
Input Data: Select option 1 and enter numbers separated by spaces (e.g., 5 20 15 10).

Analyze: Choose from options 2 or 6 to see statistical breakdowns like mean, minimum, and maximum values.

Transform: Use options 4 or 5 to filter your data by a threshold or sort the list in your preferred order.

Project Structure
project4.py: The main source code containing the logic for data processing and the user interface.

dataset_summary: A global dictionary used to track the count and mean of the current dataset.


https://drive.google.com/file/d/1cPxuICklQvuI07b685sj51vc5iAajp4U/view?usp=drive_link
