def average_of_three(a, b, c):
    return (a + b + c) / 3

score_1 = float(input("Score 1: "))
score_2 = float(input("Score 2: "))
score_3 = float(input("Score 3: "))

avg = average_of_three(score_1, score_2, score_3)
print(f"Average: {avg:.1f}")