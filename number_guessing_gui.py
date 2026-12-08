import tkinter as tk
from tkinter import messagebox
from number_guessing_game import new_secret, check_guess
s = new_secret()
attempt = 0
def handle_guess():
    global attempt, s
    
    try:
        guess = int(entry.get())
        attempt += 1
        if guess == s:
            feedback_label.config(text="Congratulations! You guessed the number in " + str(attempt) + " attempts.")
            
            guess_button.config(state=tk.DISABLED)
            play_again = messagebox.askyesno("Game Over", "Do you want to play again?")
            if play_again:
                s = new_secret()
                attempt = 0
                feedback_label.config(text="")
                entry.delete(0, tk.END)
                guess_button.config(state=tk.NORMAL)
            else:
                
             feedback_label.config(text="Thank you for playing! Hope you had fun.")
        
        

        elif attempt >= 5:
            feedback_label.config(text="Sorry, you have used all your attempts. The number was " + str(s))
            
            guess_button.config(state=tk.DISABLED)
            play_again = messagebox.askyesno("Game Over", "Do you want to play again?")
            if play_again:
                s = new_secret()
                attempt = 0
                feedback_label.config(text="")
                entry.delete(0, tk.END)
                guess_button.config(state=tk.NORMAL)
            else:
                feedback_label.config(text="Thank you for playing! Hope you had fun.")
        else:
            result = check_guess(guess, s)
            feedback_label.config(text= "You Entered: " + str(guess) + " - " + result)

    except ValueError:
        feedback_label.config(text="Please enter a valid Integer number.")
        return
    
   
if __name__ == "__main__":

  root = tk.Tk()
  root.title("Number Guessing Game")
  title_label = tk.Label(root, text="Welcome to the Number Guessing Game!", font=("Helvetica", 16))
  title_label.pack()
  instruction_label = tk.Label(root, text="Guess a number between 1 and 100:")
  instruction_label.pack()
  entry = tk.Entry(root)
  entry.pack()
  guess_button = tk.Button(root, text= "Guess", command=handle_guess)
  guess_button.pack()
  feedback_label = tk.Label(root, text="")
  feedback_label.pack()
  root.mainloop()

