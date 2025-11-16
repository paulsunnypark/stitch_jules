# -*- coding: utf-8 -*-
import random

def run_quiz(language, words):
    """Runs a quiz for the selected language."""
    word_list = list(words.keys())
    random.shuffle(word_list)
    score = 0

    for word_en in word_list:
        translation = words[word_en]
        guess = input(f"What is the {language} word for '{word_en}'? ")
        if guess.lower() == translation.lower():
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong. The correct answer is '{translation}'.\n")

    print(f"Quiz complete! Your score: {score}/{len(word_list)}")

def main():
    """Main function to run the language learning application."""
    print("Welcome to the Language Learning App!")

    languages = {
        "1": {
            "name": "Spanish",
            "words": {
                "hello": "hola",
                "goodbye": "adiós",
                "cat": "gato",
                "dog": "perro",
                "house": "casa"
            }
        },
        "2": {
            "name": "French",
            "words": {
                "hello": "bonjour",
                "goodbye": "au revoir",
                "cat": "chat",
                "dog": "chien",
                "house": "maison"
            }
        }
    }

    while True:
        print("\nPlease select a language to learn:")
        for key, lang_data in languages.items():
            print(f"{key}. {lang_data['name']}")

        choice = input("Enter the number of the language (or 'q' to quit): ")

        if choice.lower() == 'q':
            print("Thanks for learning. Goodbye!")
            break

        if choice in languages:
            selected_lang = languages[choice]
            print(f"\nStarting a quiz for {selected_lang['name']}...")
            run_quiz(selected_lang['name'], selected_lang['words'])
        else:
            print("\nInvalid choice. Please try again.")

if __name__ == "__main__":
    main()
