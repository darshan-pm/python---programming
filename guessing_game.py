secret_number = 7
guess = int(input("Guess a number between 1 and 20: "))
while secret_number != guess:
    guess = int(input("Try again: "))
    
    print("Congratulations! You guessed it!")