# RPS_game.py

import random

def play(player1, player2, num_games, verbose=False):
    p1_score = 0
    p2_score = 0
    tie_score = 0

    prev_play1 = ""
    prev_play2 = ""

    for game in range(num_games):
        move1 = player1(prev_play2)
        move2 = player2(prev_play1)

        if move1 not in ["R", "P", "S"]:
            move1 = random.choice(["R", "P", "S"])
        if move2 not in ["R", "P", "S"]:
            move2 = random.choice(["R", "P", "S"])

        if verbose:
            print(f"Game {game+1}: {move1} vs {move2}")

        if move1 == move2:
            tie_score += 1
        elif (
            (move1 == "R" and move2 == "S") or
            (move1 == "P" and move2 == "R") or
            (move1 == "S" and move2 == "P")
        ):
            p1_score += 1
        else:
            p2_score += 1

        prev_play1 = move1
        prev_play2 = move2

    print(f"\nFinal results after {num_games} games:")
    print(f"Player 1 wins: {p1_score}")
    print(f"Player 2 wins: {p2_score}")
    print(f"Ties: {tie_score}")
    print(f"Win rate: {round(p1_score / num_games * 100, 2)}%")
    return p1_score, p2_score, tie_score


# Example opponent bots

def quincy(prev_play, opponent_history=[]):
    choices = ["R", "P", "S", "R", "P"]
    if prev_play:
        opponent_history.append(prev_play)
    return choices[len(opponent_history) % len(choices)]


def abbey(prev_play, opponent_history=[]):
    if prev_play:
        opponent_history.append(prev_play)
    guess = "R"
    if len(opponent_history) > 2:
        guess = opponent_history[-1]
    return guess


def kris(prev_play, opponent_history=[]):
    if prev_play:
        opponent_history.append(prev_play)
    if len(opponent_history) > 3 and opponent_history[-1] == opponent_history[-2]:
        return "S"
    return "R"


def mrugesh(prev_play, opponent_history=[]):
    if prev_play:
        opponent_history.append(prev_play)
    freq = {"R": 0, "P": 0, "S": 0}
    for move in opponent_history:
        freq[move] += 1
    most_common = max(freq, key=freq.get)
    counter = {"R": "P", "P": "S", "S": "R"}
    return counter[most_common]
