# FUNCTIONS



# For option 2
def show(d1,d2,n1,n2):
     return f"{n1}: {d1} "+f"{n2}: {d2}"

# For option 3
def showhigh(d1, d2):
    # merge both dictionaries into one, tagging team info
    combined = {}
    for player, runs in d1.items():
        combined[f"{player} ({n1})"] = runs
    for player, runs in d2.items():
        combined[f"{player} ({n2})"] = runs

    if not combined:
        return "No players yet!"

    key = max(combined, key=combined.get)
    value = combined[key]
    return f"{key}: {value}"
        
# ARRAYS 

# for teams
n1 = input("Enter Team 1 Name: ")

n2 = input("Enter Team 2 Name: ")

d1 = {}
d2 = {}
# For player name and runs
name_and_run_1 = {}
name_and_run_2 = {}


while True:
    print('''Choose an option:
1. Add runs
2. Show scoreboard
3. Show top scorer
4. Exit''') 
    choice = input("Enter Choice: ")

    # for choice 1
    if(choice=='1'):
        team_choice = input(f"Which team? ({n1}/{n2}): ")
        if team_choice == n1:
            name1 = input("Enter player name: ")
            run1 = int(input("Enter player run: "))
            name_and_run_1[name1] = name_and_run_1.get(name1, 0) + run1
        elif team_choice == n2:
            name2 = input("Enter player name: ")
            run2 = int(input("Enter player run: "))
            name_and_run_2[name2] = name_and_run_2.get(name2, 0) + run2
        else:
            print("Invalid team!")

    # for choice 2
    elif(choice=='2'):
        print(show(name_and_run_1,name_and_run_2,n1,n2))

    # for choice 3
    elif(choice=='3'):
        print(showhigh(name_and_run_1,name_and_run_2))

    # for choice 4
    elif(choice=='4'):
        print("Exited Goodbye!")
        break

    else:
        print("Invalid Choice")