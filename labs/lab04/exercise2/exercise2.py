# Lab 04 Exercise 2: Judges' Final Score
def calculate_final_score(scores):
    if len(scores) < 3:
        return 0

    total = 0
    highest = scores[0]
    lowest = scores[0]

    for score in scores:
        total = total + score
        if score > highest:
            highest = score 
        if score < lowest:
            lowest = score 

    remaining_sum = total - highest - lowest
    remaining_count = len(scores) - 2
    final_total = remaining_sum / remaining_count

    return final_total