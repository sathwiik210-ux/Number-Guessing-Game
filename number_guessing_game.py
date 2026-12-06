
#computer guesses a random number between 1 and 100
import random
while True:
    s = random.randint(1, 100)
    attempt =0
    guess = 0
    
    while guess != s and attempt < 5:
        try:
            guess = int(input("Guess a number between 1 and 100: "))
        except ValueError:
            print("Please enter a valid Integer number.")
            continue

        attempt += 1
        if guess < s:
            print("Too low!")
        elif guess > s:
            print("Too high!")
    if guess == s:
        print("Congratulations! You guessed the number in", attempt, "attempts.")
    else:
        print("Sorry, you have used all your attempts. The number was ", s)

    again = input("Do you want to play again? (yes/no): ")
    if again.lower() != "yes":
        print("Thank you for playing! Hope you had fun!")
        break
