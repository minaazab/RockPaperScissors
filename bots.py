import random
from datamanip import freq, winPercent, lineCount
from frequencyLearners import freqLearner, upFreqLearner
from markov import markovStyle


#choices available to bots
seq = ["Rock", "Paper", "Scissors"]
mem = {
    "Rounds": 0,
    "Prev": 0,
    "Rock": 0,
    "Paper": 0,
    "Scissors": 0,
    "afterRock": {
        "Rock": 0,
        "Paper": 0,
        "Scissors": 0,
    },
    "afterPaper": {        
        "Rock": 0,
        "Paper": 0,
        "Scissors": 0,
    },
    "afterScissors":{         
        "Rock": 0,
        "Paper": 0,
        "Scissors": 0,
    },
}


#function to find a winner
def winner(botA, botB):
    c1 = botA
    c2 = botB
    w1 = "Bot A"
    w2 = "Bot B"
    if(c1 == "Rock" and c2 == "Paper"):
        return w2
    elif(c1 == "Rock" and c2 == "Scissors"):
        return w1
    elif(c1 == "Scissors" and c2 == "Paper"):
        return w1
    elif(c1 == "Scissors" and c2 == "Rock"):
        return w2
    elif(c1 == "Paper" and c2 == "Rock"):
        return w1
    elif(c1 == "Paper" and c2 == "Scissors"):
        return w2
    elif(c1 == c2):
        return "Tie"

#function to give user control over how many times the bots play
def play(n):
    while n > 0:
        #creates a text file to store data of the games
        text = open('data.txt', 'a')
        rtext = open('data.txt', 'r')

        #bots make a choice
        play = 0
        botB = random.choice(seq)
        botA = markovStyle(botB, mem)
        play += 1

        #writes information into the file
        if(rtext.readline()):
            tracker = '\n' + botA + "|" + botB + " - " + winner(botA, botB)
        else:
            tracker = botA + "|" + botB + " - " + winner(botA, botB)
        text.write(tracker)
        rtext.close
        text.close
        n-=1
    
def playUser(n):
    while n > 0:
        #creates a text file to store data of the games
        text = open('data.txt', 'a')
        rtext = open('data.txt', 'r')
        
        #bots make a choice
        choice = input("\nChoose Rock, Paper, or Scissors (R/P/S): ").upper()
        if choice == "R":
            choice = "Rock"
        elif choice == "P":
            choice = "Paper"
        elif choice == "S":
            choice = "Scissors"
        else:
            print("invalid input - making a random choice for you")
            choice = random.choice(seq)
        play = 0
        botB = choice
        botA = markovStyle(botB, mem)
        play += 1

        #writes information into the file
        if(rtext.readline()):
            tracker = '\n' + botA + "|" + botB + " - " + winner(botA, botB)
        else:
            tracker = botA + "|" + botB + " - " + winner(botA, botB)

        text.write(tracker)
        rtext.close
        text.close
        if winner(botA, botB) == "Bot B":
            print('\n' + botA + "|" + botB + " - " + "User")
        else:
            print(tracker)
        n-=1

#input from user
numPlays = 0
user = input("Would you like to play the bot or automate it? (P/A/STOP): ").upper()
numPlays = int(input("How many times should the bots play? Give me a number: "))


if user == "A":
    play(numPlays)
    

elif user == "P":
    playUser(numPlays)



if(lineCount() > numPlays):
    count = lineCount() - numPlays
else:
    count = 0

winPercent("\n", count)
