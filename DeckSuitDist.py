import random
import copy
import datetime

suits = []
handsize : int
rolledhands : int

heldreds : int
heldgreens : int
heldblues : int
heldoranges : int
heldpurples : int

decksize : int

starttime = 0.0

deck = []
handtypes = ["six type", "five type", "four type", "three type", "two type", "quad two", "double three", "triple two", "full house", "double two", "five unique", "four unique", ]

#6,5,4,3,2,4x2,2x3,3x2,3+2,2x2,5x1,4x1
finalhanddist : list[int] = [0,0,0,0,0,0,0,0,0,0,0,0]
checkedhands : int = 0


class Main:
    def handcount(a : dict):
        if a.count(6):
            finalhanddist[0] += 1
        elif a.count(5):
            finalhanddist[1] += 1
        elif a.count(4):
            finalhanddist[2] += 1
        elif a.count(3):
            finalhanddist[3] += 1
        elif a.count(2):
            finalhanddist[4] += 1

        if a.count(2) >= 4:
            finalhanddist[5] += 1
        elif a.count(3) >= 2:
            finalhanddist[6] += 1
        elif a.count(2) >= 3:
            finalhanddist[7] += 1
        elif a.count(3) >= 1 and a.count(2) >= 1:
            finalhanddist[8] += 1
        elif a.count(2) == 2: 
            finalhanddist[9] += 1

        if a.count(1) + a.count(2) + a.count(3) + a.count(4) >= 5:
            finalhanddist[10] += 1
        elif (a.count(4) + a.count(3) + a.count(2) + a.count(1)) == 4:
            finalhanddist[11] += 1
        

    starttime = datetime.datetime.now()

    suitcount = int(input("# of suits in the deck: "))

    deck = [0] * suitcount

    print(deck)

    for i in range(suitcount):
        deck[i] = int(input(f"# of suit {i + 1} in the deck: "))

    handsize = int(input("# of cards in a hand: "))

    rolledhands = int(input("# of hand samples: "))

    for k in range(rolledhands):
        deckcopy = copy.deepcopy(deck)
        hand = [0] * suitcount

        for i in range(handsize):
            cardsum = 0
            randpos = random.randint(0,sum(deckcopy)-1)
            for j in range(len(deckcopy)):
                #test if a 0 check is faster or slower
                print(deckcopy[j] + cardsum, randpos)
                if deckcopy[j] + cardsum < randpos:
                    cardsum += deckcopy[j]
                else:
                    print("greater")
                    deckcopy[j] -= 1
                    hand[j] += 1
                    break

        print(hand)
        
        handcount(hand)
        checkedhands += 1
    
    print(finalhanddist)
    for i in range(len(finalhanddist)):
        if finalhanddist[i] != 0:
            print(float(finalhanddist[i])/float(checkedhands), " of " ,handtypes[i])


    print(datetime.datetime.now() - starttime)