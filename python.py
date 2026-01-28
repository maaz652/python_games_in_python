import random
import time

number = random.randint(1, 100)

def intro ():
    print("May i ask you for ur name? ")
    global name

    name = input()
    print(name+ "welcome to the number guessing game guess number between 1 to 100! ")
    if (number%2==0):
        x = 'even'
    else:
        x = 'odd'
        print("\nThis is an {} number".format(x))
        time.sleep(5)
        print("Go Ahead and start guessing")

def pick():
    guessestaken = 0

    while guessestaken < 6:
        time.sleep(.25)
        enter = input()

        try:
            guess = int(enter)

            if guess <= 100 and guess>=1:
                guessestaken = guessestaken + 1

                if guessestaken < 6:
                    if guess < number:
                        print("Your guess is too low")

                        if guess > number:
                            print("Your guess is too high")

                            if guess == number:
                                break

                            if guess>100 or guess<1:
                                print("that number is not in range! ")
                                time.sleep(.25)
                                print("Please enter a number between 1 to 100")
        except ValueError:
            print("I don't think that" + enter + "is a number" )

            if guess == number:
                guessestaken = str(guessestaken)
                print("good job {} you guessed my number in {} guesses!".format(name, guessestaken))

                if guess != number:
                    print("Nope the number i was thinking was " + str(number))

                    playagain = "yes"
                    while playagain == "yes" or playagain == "y" or playagain == "YES":
                        intro()
                        pick()
                        print("do u want to play again?")
                        playagain = input()