def get_guess():
    guess = int(input("Enter a guess: "))
    return guess

def main():
    answer = 5
    guess = get_guess()
    if guess == answer:
        print("Good job!")
    else:
        print("Incorrect")

main()