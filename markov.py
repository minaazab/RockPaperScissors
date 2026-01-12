import random
seq = ["Rock", "Paper", "Scissors"]
def markovStyle(bot, stats):
    maxes = []
    stats["Rounds"] += 1

    if stats["Rounds"] <= 5:
        move = random.choice(seq)
        stats["Prev"] = bot
        return move
    if stats["Rounds"] > 5:
        maxed = max(stats[(f"after{stats["Prev"]}")].values())
        for k, v in stats[(f"after{stats["Prev"]}")].items():
            if v == maxed:
                maxes.append(k)
        if len(maxes) == 0:
            maxes = seq

    if bot == "Rock":
        stats[(f"after{stats["Prev"]}")]["Rock"] += 1
    elif bot == "Paper":
        stats[(f"after{stats["Prev"]}")]["Paper"] += 1
    elif bot == "Scissors":
        stats[(f"after{stats["Prev"]}")]["Scissors"] += 1
     
    stats["Prev"] = bot
    
    if stats["Rounds"] > 5:
        return random.choice(maxes)
        
