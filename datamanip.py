import re

def lineCount():
    file = open('data.txt', 'r')
    total = 0
    for line in file.readlines():
        total += 1
    file.close
    return total


def freq(bot):
    if(bot == "botA"):
        i = 0
    elif(bot == "botB"):
        i = 1
    file = open('data.txt', 'r')
    scissors = 0
    rock = 0
    paper = 0
    for line in file.readlines():
        play = re.split(r'[|-]', line.replace(' ', '').replace('\n', ''))

        if play[i] == "Rock":
            rock += 1
        elif play[i] == "Paper":
            paper += 1
        elif play[i] == "Scissors":
            scissors += 1
    file.close
    return rock, paper, scissors

def winPercent(num):
    total = 0
    file = open('data.txt', 'r')
    for _ in range(num):
        next(file)

    winA = 0
    winB = 0
    tied = 0
    botA = "BotA"
    botB = "BotB"
    tie = "Tie"
    for line in file.readlines():
        play = re.split(r'[|-]', line.replace(' ', '').replace('\n', ''))
        total += 1
        if(play[2] == botA):
            winA += 1
        if(play[2] == botB):
            winB += 1
        if(play[2] == tie):
            tied += 1
    print("BotA wins: ", winA, "/", total, ": ", winA/total)
    print("BotB wins: ", winB, "/", total, ": ", winB/total)
    print("Ties: ", tied, "/", total, ": ", tied/total)
    file.close

