def letter_grade(score):
    
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    else:
        return 'F'

for score in [85, 92, 98]:
    print(f"You letter grade is: {letter_grade(score)}")