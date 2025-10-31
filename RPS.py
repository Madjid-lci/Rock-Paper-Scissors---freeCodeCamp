# RPS.py

def player(prev_play, opponent_history=[]):
    # Record opponent's last move
    if prev_play != "":
        opponent_history.append(prev_play)

    # First round
    if not opponent_history:
        return "R"

    # Counter the opponent's most frequent move
    moves_count = {"R": 0, "P": 0, "S": 0}
    for move in opponent_history:
        moves_count[move] += 1

    most_common = max(moves_count, key=moves_count.get)
    counter = {"R": "P", "P": "S", "S": "R"}
    guess = counter[most_common]

    # Add pattern detection: if they repeat same move, change counter
    if len(opponent_history) > 2:
        if opponent_history[-1] == opponent_history[-2]:
            # If they repeat the same move twice, counter it directly
            guess = counter[opponent_history[-1]]
        else:
            # If not repeating, stay with most common logic
            guess = counter[most_common]

    # Add small randomness every few rounds to break loops
    if len(opponent_history) % 10 == 0:
        guess = counter[counter[most_common]]

    return guess
