import random

def main():
# flip a coin
    toss = input("Press A to toss the coin: ")
    
    if toss == 'A':
        coin = random.randint(1,2)

        if coin == 1:
            print("Heads")
        elif coin == 2:
            print("Tails")

main()





