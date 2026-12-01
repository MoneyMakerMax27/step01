answer = "yes" 
rounds = 0

while answer == "yes":
    rounds = rounds + 1
    print(f"playing round {rounds}...")
    answer = input("wanna try again? (yes/no): "). lower()

print("Thanks for playing!")