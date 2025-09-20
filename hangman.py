import random

class HangmanGame:
    def __init__(self):
        self.words = ["python", "programming", "hangman", "computer", "keyboard"]
        self.max_attempts = 6
        self.reset_game()
    
    def reset_game(self):
        self.secret_word = random.choice(self.words)
        self.guessed_letters = []
        self.attempts_left = self.max_attempts
        self.game_over = False
        self.won = False
    
    def display_word(self):
        displayed = ""
        for letter in self.secret_word:
            if letter in self.guessed_letters:
                displayed += letter + " "
            else:
                displayed += "_ "
        return displayed.strip()
    
    def get_hangman_art(self):
        stages = [
            """
               ------
               |    |
               |    
               |    
               |    
               |    
            --------
            """,
            """
               ------
               |    |
               |    O
               |    
               |    
               |    
            --------
            """,
            """
               ------
               |    |
               |    O
               |    |
               |    
               |    
            --------
            """,
            """
               ------
               |    |
               |    O
               |   /|
               |    
               |    
            --------
            """,
            """
               ------
               |    |
               |    O
               |   /|\\
               |    
               |    
            --------
            """,
            """
               ------
               |    |
               |    O
               |   /|\\
               |   / 
               |    
            --------
            """,
            """
               ------
               |    |
               |    O
               |   /|\\
               |   / \\
               |    
            --------
            """
        ]
        return stages[self.max_attempts - self.attempts_left]
    
    def make_guess(self, letter):
        if self.game_over or letter in self.guessed_letters:
            return
        
        self.guessed_letters.append(letter)
        
        if letter not in self.secret_word:
            self.attempts_left -= 1
        
        # Check win/lose conditions
        if all(l in self.guessed_letters for l in self.secret_word):
            self.game_over = True
            self.won = True
        elif self.attempts_left <= 0:
            self.game_over = True
    
    def play(self):
        print("Welcome to Hangman!")
        print("Try to guess the word one letter at a time.")
        print(f"You have {self.max_attempts} incorrect guesses allowed.")
        
        while not self.game_over:
            print("\n" + "="*40)
            print(self.get_hangman_art())
            print(f"Word: {self.display_word()}")
            print(f"Guessed letters: {', '.join(sorted(self.guessed_letters))}")
            print(f"Attempts left: {self.attempts_left}")
            
            guess = input("Enter a letter: ").lower()
            
            if len(guess) != 1 or not guess.isalpha():
                print("Please enter a single letter.")
                continue
            
            self.make_guess(guess)
        
        # Game over screen
        print("\n" + "="*40)
        print(self.get_hangman_art())
        
        if self.won:
            print(f"Congratulations! You guessed the word: {self.secret_word}")
        else:
            print(f"Game over! The word was: {self.secret_word}")
        
        play_again = input("\nWould you like to play again? (y/n): ").lower()
        if play_again == 'y':
            self.reset_game()
            self.play()
        else:
            print("Thanks for playing!")

# Run the game
if __name__ == "__main__":
    game = HangmanGame()
    game.play()