import random 
def guess_number():
    print("wlcome to the number guessing game!")
    print("i am thinking of anumber between 1 to 100")
secret_number = random.randint(1,100)
attempts = 0
while True:
    try:
        guess = int(input("enter your guess:"))
        attempts += 1
        if guess < secret_number:
            print("too low! try again.")
        elif guess > secret_number:
            print("too high! try again.")
        else:
            print(f"congratulations! you guesses the number {secret_number} in {attempts} attempts.")
            break
    except ValueError:
        print("invalid input! please enter a valid number.")
        

   