import random

number = random.randint(0,1000)

score = 0


while True:
    num = int(input("Enter a number: "))

    if num > number:
      print("Your number is greater")
      continue
    elif num < number:
     print("Your number is less")
     continue
    else:
       print("Congrats! You win")
       score += 1
       c_input = input("Do you want to play again? (y/n): ").lower()
       if c_input == 'y':
           number = random.randint(0, 1000)
           continue
       else:
           print(score)
           break


