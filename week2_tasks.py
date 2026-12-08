num = int(input("Enter a number for multiplication table: "))
print(f"\nMultiplication Table of {num}:")
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
names = ["Amit", "Priya", "Rahul", "Sneha", "Vikram", "Anjali", "Rohan", "Pooja", "Karan", "Neha"]
marks = [78, 92, 65, 88, 54, 95, 71, 83, 60, 89]

highest_mark = max(marks)
lowest_mark = min(marks)
topper = names[marks.index(highest_mark)]
lowest_scorer = names[marks.index(lowest_mark)]

average = sum(marks) / len(marks)
above_avg_count = sum(1 for m in marks if m > average)

print("Topper:", topper, "with", highest_mark, "marks")
print("Lowest Scorer:", lowest_scorer, "with", lowest_mark, "marks")
print("Class Average:", average)
print("Students scoring above average:", above_avg_count)
import random

secret_number = random.randint(1, 50)
tries = 0

print("Welcome to Guess the Number Game! (Guess between 1 and 50)")

while True:
    guess = int(input("Enter your guess: "))
    tries += 1
    
    if guess > secret_number:
        print("Too high! Try again.")
    elif guess < secret_number:
        print("Too low! Try again.")
    else:
        print(f"Congratulations! You guessed it in {tries} tries.")
        break
