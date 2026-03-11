# How My Language Project Works

This project is a desktop application built using **Python** and **Tkinter**. It helps users learn basic phrases in different languages by using a digital "Flashcard" system.

## 1. Project Structure
The project has two main files:
1.  `data.json`: This acts as my database. It stores the words and their translations in a structured format (JSON).
2.  `main.py`: This is the brain of the application. It contains the code to draw the windows and handle the logic.

## 2. Key Concepts Used

### A. Libraries
I used three libraries:
-   `tkinter`: For creating the Graphic User Interface (GUI), so it has windows and buttons instead of just text on a black screen.
-   `json`: To read the easy-to-edit data file.
-   `random`: To pick random words so the learning order is different every time.

### B. Class Structure (`LanguageApp`)
I wrapped my entire program in a Python Class called `LanguageApp`. This is good practice because it keeps all the data (like which language is currently selected) and actions (like showing the next word) together in one place.

*   **`__init__`**: This is the "constructor". It runs as soon as the app starts. It sets up the window and loads the data.
*   **`load_data`**: Open the JSON file. If the file is missing, it creates an empty dictionary to prevent crashing.
*   **`clear_screen`**: A helper function (cleaning tool) that deletes all buttons/labels from the screen before drawing a new page. This allows me to switch between the "Menu" and "Learning" screens easily without opening new windows.

### C. The logic
1.  **Menu**: I loop through the keys in my JSON data to verify which languages I have. I create a button for each one dynamically.
2.  **Learning**: When you click a language, I store that choice in `self.current_language`.
3.  **Next Word**:
    -   I get the list of English phrases for that language.
    -   `random.choice()` picks one for me.
    -   I update the big text label (`english_label`).
    -   I set the `translation_label` to "???" to hide the answer.
4.  **Show Translation**: Since I know the current phrase (stored in `self.current_phrase`), I look it up in my dictionary (`self.data`) and update the `translation_label` text to show the result.

## 3. Why JSON?
I used JSON instead of writing the words directly inside the Python code. This makes the project "Scalable". If I want to add "Russian" later, I just open `data.json` and add it. I don't have to touch the complex Python code.
