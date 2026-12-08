
#computer guesses a random number between 1 and 100
import random
def new_secret():
    return random.randint(1,100)
def check_guess(guess, secret):
    if guess < secret:
        return "Too low!"
    elif guess > secret:
        return "Too high!"
    else:
        return "Correct!"
if __name__ == "__main__":
  

  while True:
    s = new_secret()
    attempt =0
    guess = 0
    
    while guess != s and attempt < 5:
        try:
            guess = int(input("Guess a number between 1 and 100: "))
        except ValueError:
            print("Please enter a valid Integer number.")
            continue

        attempt += 1
        result = check_guess(guess, s)
        print(result)
    if guess == s:
        print("Congratulations! You guessed the number in", attempt, "attempts.")
    else:
        print("Sorry, you have used all your attempts. The number was ", s)

    again = input("Do you want to play again? (yes/no): ")
    if again.lower() != "yes":
        print("Thank you for playing! Hope you had fun!")
        break
