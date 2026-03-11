import tkinter as tk
from tkinter import messagebox
import json
import random

# This helps us manipulate the font size
import tkinter.font as tkfont

class LanguageApp:
    def __init__(self, root):
        """
        This is the constructor function. It runs immediately when we create the App.
        It sets up the main window and loads the data.
        """
        self.root = root
        self.root.title("My Language Teacher")
        self.root.geometry("600x400") # Width x Height of the window
        
        # 1. Load the words from our data file
        self.load_data()
        
        # 2. Keep track of the current state
        self.current_language = None  # Which language is selected?
        self.current_phrase = None    # Which phrase is currently showing?
        
        # 3. Create the Main Menu screen first
        self.create_main_menu()

    def load_data(self):
        """
        Reads the 'data.json' file to get all our words.
        """
        try:
            with open('data.json', 'r', encoding='utf-8') as f:
                self.data = json.load(f)
        except FileNotFoundError:
            messagebox.showerror("Error", "data.json file not found!")
            self.data = {}

    def clear_screen(self):
        """
        Removes everything from the window so we can draw a new screen.
        """
        for widget in self.root.winfo_children():
            widget.destroy()

    def create_main_menu(self):
        """
        This function draws the first screen where you pick a language.
        """
        self.clear_screen()
        
        # Title Label
        title_font = tkfont.Font(family="Helvetica", size=24, weight="bold")
        title_label = tk.Label(self.root, text="Select a Language to Learn", font=title_font, pady=20)
        title_label.pack()

        # Create a button for each language in our data
        # We loop through the keys (Italian, French, etc.)
        for language in self.data.keys():
            btn = tk.Button(self.root, 
                          text=language, 
                          font=("Arial", 14), 
                          width=20, 
                          bg="#e1e1e1",
                          # We use lambda to pass the specific language name to the function
                          command=lambda l=language: self.start_learning(l))
            btn.pack(pady=5)

        # Exit Button
        exit_btn = tk.Button(self.root, text="Exit", font=("Arial", 12), fg="red", command=self.root.quit)
        exit_btn.pack(pady=20)

    def start_learning(self, language):
        """
        This function sets the chosen language and switches to the learning screen.
        """
        self.current_language = language
        self.create_learning_screen()
        self.next_word() # Immediately show the first word

    def create_learning_screen(self):
        """
        This function draws the screen where words are shown.
        """
        self.clear_screen()

        # Top Bar with Back Button and Title
        top_frame = tk.Frame(self.root)
        top_frame.pack(fill="x", padx=10, pady=10)

        back_btn = tk.Button(top_frame, text="< Back to Menu", command=self.create_main_menu)
        back_btn.pack(side="left")

        header_label = tk.Label(top_frame, text=f"Learning: {self.current_language}", font=("Arial", 16, "bold"))
        header_label.pack(side="left", padx=20)

        # The Card Area (Middle)
        self.card_frame = tk.Frame(self.root, bd=2, relief="groove", padx=50, pady=50)
        self.card_frame.pack(pady=20, expand=True)

        # English Phrase Label
        self.english_label = tk.Label(self.card_frame, text="Press Next", font=("Helvetica", 24))
        self.english_label.pack(pady=10)

        # Translation Label (initially hidden or empty)
        self.translation_label = tk.Label(self.card_frame, text="", font=("Helvetica", 24, "bold"), fg="blue")
        self.translation_label.pack(pady=10)

        # Buttons Area (Bottom)
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(side="bottom", pady=30)

        self.show_btn = tk.Button(btn_frame, text="Show Meaning", font=("Arial", 14), bg="lightblue", command=self.show_translation)
        self.show_btn.pack(side="left", padx=10)

        self.next_btn = tk.Button(btn_frame, text="Next Word >", font=("Arial", 14), bg="lightgreen", command=self.next_word)
        self.next_btn.pack(side="left", padx=10)

    def next_word(self):
        """
        Picks a random word from the selected language list and shows it.
        """
        # Get all words for the current language
        words_dict = self.data[self.current_language]
        english_phrases = list(words_dict.keys())
        
        # Pick a random one
        phrase = random.choice(english_phrases)
        self.current_phrase = phrase
        
        # Update the labels
        self.english_label.config(text=phrase)
        self.translation_label.config(text="???") # Hide the answer
        
        # Enable the show button again if it was disabled (optional)
        self.show_btn.config(state="normal")

    def show_translation(self):
        """
        Reveals the translation of the current phrase.
        """
        if self.current_phrase:
            # Look up the translation
            translation = self.data[self.current_language][self.current_phrase]
            self.translation_label.config(text=translation)

# --- Standard Boilerplate to run the app ---
if __name__ == "__main__":
    # Create the main window object
    root = tk.Tk()
    
    # Initialize our application logic
    app = LanguageApp(root)
    
    # Start the main event loop (waits for clicks)
    root.mainloop()
