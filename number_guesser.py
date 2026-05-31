score = 0
secret_number = 7
guess = int(input("Enter a number: "))

while guess != secret_number:
    if guess > secret_number:
        print("Number is to high, try again!")
    else:
        print("Number is too low, try again!")
    guess = int(input("Enter a number: "))

score +=1
print(f"You guessed correctly! Score: {score}")