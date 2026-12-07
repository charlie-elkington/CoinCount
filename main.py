valid_coins = ["1p", "2p", "5p", "10p", "20p", "50p", "£1", "£2"]

coins = {
        "1p": {"coin_value": 1,
               "bag_value": 1.00,
               "bag_weight": 356,
               "coin_weight": 3.65},

        "2p": {"coin_value": 2,
               "bag_value": 1.00,
               "bag_weight": 356,
               "coin_weight": 7.12},

        "5p": {"coin_value": 5,
               "bag_value": 5.00,
               "bag_weight": 325,
               "coin_weight": 3.25},

        "10p":  {"coin_value": 10,
                 "bag_value": 5.00,
                 "bag_weight": 325,
                 "coin_weight": 6.50},

        "20p":  {"coin_value": 20,
                 "bag_value": 10.00,
                 "bag_weight": 250,
                 "coin_weight": 5.00},

        "50p":  {"coin_value": 50,
                 "bag_value": 10.00,
                 "bag_weight": 160,
                 "coin_weight": 8.00},

        "£1": {"coin_value": 100,
               "bag_value": 20.00,
               "bag_weight": 175,
               "coin_weight": 8.75},

        "£2": {"coin_value": 200,
               "bag_value": 20.00,
               "bag_weight": 120,
               "coin_weight": 12.00}
        }


# Tells user how many coins to add/ remove if weight is mismatched
def add_remove_coins():
    if weight < coins[coin_type]["bag_weight"]:
        bag_weight = coins[coin_type]["bag_weight"]
        difference = bag_weight - weight

        coins_add = difference // coins[coin_type]["coin_weight"]
        print(f"add {coins_add} coins")
    else:
        bag_weight = coins[coin_type]["bag_weight"]
        difference = weight - bag_weight

        coins_remove = difference // coins[coin_type]["coin_weight"]
        print(f"remove {coins_remove} coins")


# gives user 3 options: input coins, view list, stop
def choice():
    choice = input("Input coins[1], view list[2] or stop[3]: ")

    while len(choice) != 1 or choice not in "123":
        print("Not a valid choice")
        choice = input("Input coins[1], view list[2] or stop[3]: ")

    return choice


# reading text file, storing in dict
try:
    f = open("CoinCount.txt", "r")
    lines = f.readlines()
    f.close()
    names = {
        '''
        name = {
                bags checked: int,
                incorrect bags: int,
                value: float,
                accuracy: float
                }
        '''
        }

    for line in lines:
        parts = line.strip("\n").split(",")
        names[parts[0]] = {
                           "bags_checked": parts[1].strip(),
                           "incorrect_bags": parts[2].strip(),
                           "value": parts[3].strip(),
                           "accuracy": parts[4].strip()
                           }


except FileNotFoundError:
    f = open("CoinCount.txt", "w")
    f.close()
    names = {
        '''
        name = {
                bags checked: int,
                incorrect bags: int,
                value: float,
                accuracy: float
                }
        '''
        }


user_choice = choice()
repeat = True

if user_choice == "3":
    repeat = False

while repeat:
    if user_choice == "1":  # input coins and weight
        bags_checked = 0
        incorrect_bags = 0

        print(f"Valid coins: {valid_coins}")

        volunteer = input("Enter name: ").title()

        while volunteer == "":
            print("Name cannot be empty.")
            volunteer = input("Enter name: ").title()

        coin_type = input("Enter type of coin: ")

        while coin_type not in valid_coins:
            print("Not a valid coin.")
            coin_type = input("Enter type of coin: ")

        while True:  # weight validation
            try:
                weight = float(input("Enter weight of bag in grams: "))

                if weight == 0:
                    print("Weight cannot be 0")
                else:
                    break

            except ValueError:
                print("Not a valid float")

        if weight == coins[coin_type]["bag_weight"]:
            print("Correct number of coins")
        else:
            incorrect_bags = 1
            add_remove_coins()

        bags_checked += 1

        if volunteer in names:
            names[volunteer]["bags_checked"] = int(names[volunteer]["bags_checked"]) + bags_checked
            names[volunteer]["incorrect_bags"] = int(names[volunteer]["incorrect_bags"]) + incorrect_bags
            names[volunteer]["value"] = float((names[volunteer]["value"])) + coins[coin_type]["bag_value"]
            names[volunteer]["accuracy"] = round((((names[volunteer]["bags_checked"] - names[volunteer]["incorrect_bags"]) / names[volunteer]["bags_checked"]) * 100), 2)

            f = open("CoinCount.txt", "w")
            for name in names:
                f.write(f"{name}, {names[name]["bags_checked"]}, {names[name]["incorrect_bags"]}, {names[name]["value"]}, {names[name]["accuracy"]}\n")

            f.close()

        else:
            names[volunteer] = {}
            names[volunteer]["bags_checked"] = bags_checked
            names[volunteer]["incorrect_bags"] = incorrect_bags
            names[volunteer]["value"] = coins[coin_type]["bag_value"]
            names[volunteer]["accuracy"] = round((((bags_checked - incorrect_bags) / bags_checked) * 100), 2)

            f = open("CoinCount.txt", "w")
            for name in names:
                f.write(f"{name}, {names[name]["bags_checked"]}, {names[name]["incorrect_bags"]}, {names[name]["value"]}, {names[name]["accuracy"]}\n")

            f.close()

        user_choice = choice()

    elif user_choice == "2":
        print(f"\n{"-" * 10}\nVolunteers\n{"-" * 10}\n")
        print("Name, Bags checked, Incorrect bags, Total bag value, Accuracy")

        for name in names:
            print(f"{name}, {names[name]["bags_checked"]}, {names[name]["incorrect_bags"]}, £{names[name]["value"]}, {names[name]["accuracy"]}%")

        user_choice = choice()

    elif user_choice == "3":
        repeat = False
