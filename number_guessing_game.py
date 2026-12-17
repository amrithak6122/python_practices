# number guessing game python practices :
 
import random 

number = random.randint(1,50)

attempts = 0 

print("welcome to number guessing game ")

while True :
    guess = int(input("guess the number between 1 to 50 :"))
    attempts += 1 

    if guess < number :
        print("the guessing number is too low , try again ")

    elif guess > number :
        print("the guessing number is too high ,try again ")
        
    else :
        print(f"congratulation ! you guessed the correct number {number} in {attempts} attempts ")
        break 
print("thank you for playing the game ")


