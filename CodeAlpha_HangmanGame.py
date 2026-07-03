import random

def play_hangman():
    # 1. Predefined list of 5 words
    word_bank = ["python", "program", "developer", "science", "laptop"]
    
    # Randomly select a word from the list
    secret_word = random.choice(word_bank)
    
    # Track guessed letters and set limit for incorrect guesses
    guessed_letters = set()
    incorrect_guesses = 0
    max_attempts = 6

    print("--- Welcome to Hangman! ---")
    print(def_display_word(secret_word, guessed_letters))

    # Main game loop
    while incorrect_guesses < max_attempts:
        print(f"\nRemaining incorrect attempts allowed: {max_attempts - incorrect_guesses}")
        print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
        
        # Get user input
        guess = input("Guess a letter: ").lower().strip()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Invalid input. Please enter a single letter.")
            continue
        
        if guess in guessed_letters:
            print(f"⚠️ You already guessed '{guess}'. Try a different letter.")
            continue

        # Add guess to the tracked set
        guessed_letters.add(guess)

        # Check if the letter is in the secret word
        if guess in secret_word:
            print(f"✅ Good job! '{guess}' is in the word.")
        else:
            print(f"❌ Oops! '{guess}' is not in the word.")
            incorrect_guesses += 1

        # Display current word status
        current_status = def_display_word(secret_word, guessed_letters)
        print(current_status)

        # Check for win condition (no underscores left)
        if "_" not in current_status:
            print(f"\n🎉 Congratulations! You guessed the word: '{secret_word.upper()}'!")
            break
    else:
        # Executes if the while loop completes without a 'break' (player ran out of guesses)
        print(f"\n💀 Game Over! You ran out of attempts. The word was: '{secret_word.upper()}'.")


def def_display_word(word, guessed_set):
    """
    Helper function to build the masked string display (e.g., 'p _ t h _ n')
    """
    display = []
    for letter in word:
        if letter in guessed_set:
            display.append(letter)
        else:
            display.append("_")
    return " ".join(display)


if __name__ == "__main__":
    play_hangman()