import random


def freqLearner(botB, stats):
    stats["Rounds"] += 1
    if botB == "Rock":
        stats["Rock"] += 1
    elif botB == "Paper":
        stats["Paper"] += 1
    elif botB == "Scissors":
        stats["Scissors"] += 1

    if(stats["Rounds"] < 5):
        seq1 = ["Rock", "Paper", "Scissors"]

        move = random.choice(seq1)
        return move
    
    plan = max(stats["Rock"], stats["Paper"], stats["Scissors"])
    if stats["Rock"] == stats["Paper"] == stats["Scissors"]:
        seq1 = ["Rock", "Paper", "Scissors"]
    elif plan == stats["Rock"]:
        seq1 = ["Paper"]
        if stats["Rock"] == stats["Paper"]:
            seq1 = ["Rock", "Paper", "Scissors"]
        elif stats["Rock"] == stats["Scissors"]:
            seq1 = ["Rock", "Paper", "Scissors"]
    elif plan == stats["Paper"]:
        seq1 = ["Scissors"]
        if stats["Paper"] == stats["Rock"]:
            seq1 = ["Rock", "Paper", "Scissors"]
        elif stats["Paper"] == stats["Scissors"]:
            seq1 = ["Rock", "Paper", "Scissors"]
    elif plan == stats["Scissors"]:
        seq1 = ["Rock"]
        if stats["Scissors"] == stats["Rock"]:
            seq1 = ["Rock", "Paper", "Scissors"]
        elif stats["Scissors"] == stats["Paper"]:
            seq1 = ["Rock", "Paper", "Scissors"]
 
    move = random.choice(seq1)
    return move

def upFreqLearner(botB, stats):
    stats["Rounds"] += 1
    if botB == "Rock":
        stats["Rock"] += 1
    elif botB == "Paper":
        stats["Paper"] += 1
    elif botB == "Scissors":
        stats["Scissors"] += 1

    if(stats["Rounds"] < 5):
        seq1 = ["Rock", "Paper", "Scissors"]
        move = random.choice(seq1)
        return move

    plan = max(stats["Rock"], stats["Paper"], stats["Scissors"])
    if stats["Rock"] == stats["Paper"] == stats["Scissors"]:
        seq1 = ["Rock", "Paper", "Scissors"]
    elif plan == stats["Rock"]:
        seq1 = ["Paper", "Paper", "Scissors", "Rock"]
    elif plan == stats["Paper"]:
        seq1 = ["Scissors", "Scissors", "Paper", "Rock"]
    elif plan == stats["Scissors"]:
        seq1 = ["Rock", "Rock", "Paper", "Scissors"]
 
    move = random.choice(seq1)
    return move