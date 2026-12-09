from art import coffee
print("\n"*1)
print("************ VIRTUAL COFFEE MACHINE ************")
print(coffee)

MENU = {
        "espresso": {
            "ingredients": {
                "water": 50,
                "coffee": 18,
            },
            "cost": 1.5,
        },
        "latte": {
            "ingredients": {
                "water": 200,
                "milk": 150,
                "coffee": 24,
            },
            "cost": 2.5,
        },
        "cappuccino": {
            "ingredients": {
                "water": 250,
                "milk": 100,
                "coffee": 24,
            },
            "cost": 3.0,
        }
    }

resources = {
    "water": 3000,
    "milk": 2000,
    "coffee": 1000,
    "money": 0,
}

game_over = False
while not game_over:

    # TODO: 1.Ask the user to enter what they would like to have - Espresso/Latte/Cappuccino
    # TODO: 2.Ask the user to enter the money in quarters, dimes, nickels pennies
    # TODO: 3.Convert the quarters by multiplying by = $0.25, dimes = $0.10, nickels = $0.05 and pennies = $0.01
    # TODO: 4.Add up the amount entered and see if it's enough for their coffee order. If not, display the message of refunding the money and ask for the money again. If yes, then make the coffee.
    # TODO: 5.Based upon their order, take the item from the dictionary, and take the values of the ingredients. Deduct the values of the ingredients from the total amount of supplies, and update the amount in the dictionary itself..
    # TODO: 6.Display the delivery message to the user and ask if they wish to have another coffee. If not enough, display the message. If enough, repeat the process.
    # TODO: 7.When the user asks for the report, display the new values of all the three supplies.
    # TODO: 8.Wrap the whole code in a While loop and when the user inputs "off", turn the program off. Similarly, do the same if the supplies aren't enough for the next order.
    # TODO: 9.Make a file - art.py and create the ascii logo and the logo of the coffee project.

    coffee_choice = input("What would you like to have? Espresso/Latte/Cappuccino: ").lower()

    global money_quarters
    global money_dimes
    global money_nickels
    global money_pennies
    change = 0

    water_total = resources["water"]
    milk_total = resources["milk"]
    coffee_total = resources["coffee"]
    money_in_machine = resources["money"]

    def money_converter():
        money_quarters_input = float(input("How many quarters?: "))
        money_quarters = money_quarters_input * 0.25
        money_dimes_input = float(input("How many dimes? : "))
        money_dimes = money_dimes_input * 0.10
        money_nickels_input = float(input("How many nickels? : "))
        money_nickels = money_nickels_input * 0.05
        money_pennies_input = float(input("How many pennies? : "))
        money_pennies = money_pennies_input * 0.01
        global total_money
        total_money = money_quarters + money_dimes + money_nickels + money_pennies

    if coffee_choice == "espresso":
        money_converter()
        extracted_item1 = MENU["espresso"]
        espresso_ingredients = extracted_item1["ingredients"]
        water_espresso = espresso_ingredients["water"]
        coffee_espresso = espresso_ingredients["coffee"]
        cost_of_espresso = extracted_item1["cost"]
        if total_money == cost_of_espresso or total_money > cost_of_espresso:
            if resources["water"] >= water_espresso and resources["coffee"] >= coffee_espresso:
                resources["money"] += cost_of_espresso
                water_total -= water_espresso
                coffee_total -= coffee_espresso
                resources["water"] = water_total
                resources["coffee"] = coffee_total
                change = total_money - cost_of_espresso
                print("Here is your espresso!")
                print(f"Here is your change! ${change}")
                coffee_choice = input("What would you like to have? Espresso/Latte/Cappuccino: ").lower()
                if coffee_choice == "report":
                    print(f"Water in the machine = {resources["water"]}ml")
                    print(f"Milk in the machine = {resources["milk"]}ml")
                    print(f"Coffee in the machine = {resources["coffee"]}g")
                    print(f"Money in the machine = ${resources["money"]}")
                elif coffee_choice == "off":
                    game_over = True
            else:
                print("Not enough resources.")
                game_over = True
        else:
            print("Not enough money entered. Money refunded.")
            game_over = True

    elif coffee_choice == "latte":
        money_converter()
        extracted_item2 = MENU["latte"]
        latte_ingredients = extracted_item2["ingredients"]
        water_latte = latte_ingredients["water"]
        milk_latte = latte_ingredients["milk"]
        coffee_latte = latte_ingredients["coffee"]
        cost_of_latte = extracted_item2["cost"]
        if total_money == cost_of_latte or total_money > cost_of_latte:
            if resources["milk"] >= milk_latte and resources["coffee"] >= coffee_latte and resources["water"] >= water_latte:
                resources["money"] += cost_of_latte
                water_total -= water_latte
                coffee_total -= coffee_latte
                milk_total -= milk_latte
                resources["water"] = water_total
                resources["coffee"] = coffee_total
                resources["milk"] = milk_total
                change = total_money - cost_of_latte
                print("Here is your latte!")
                print(f"Here is your change! ${change}")
                coffee_choice = input("What would you like to have? Espresso/Latte/Cappuccino: ").lower()
                if coffee_choice == "report":
                    print(f"Water in the machine = {resources["water"]}ml")
                    print(f"Milk in the machine = {resources["milk"]}ml")
                    print(f"Coffee in the machine = {resources["coffee"]}g")
                    print(f"Money in the machine = ${resources["money"]}")
                elif coffee_choice == "off":
                    game_over = True
            else:
                print("Not enough resources.")
                game_over = True
        else:
            print("Not enough money entered. Money refunded.")
            game_over = True

    elif coffee_choice == "cappuccino":
        money_converter()
        extracted_item3 = MENU["cappuccino"]
        cappuccino_ingredients = extracted_item3["ingredients"]
        water_cappuccino = cappuccino_ingredients["water"]
        milk_cappuccino = cappuccino_ingredients["milk"]
        coffee_cappuccino = cappuccino_ingredients["coffee"]
        cost_of_cappuccino = extracted_item3["cost"]
        if total_money == cost_of_cappuccino or total_money > cost_of_cappuccino:
            if resources["water"] >= water_cappuccino and resources["milk"] >= milk_cappuccino and resources["coffee"] >= coffee_cappuccino:
                resources["money"] += cost_of_cappuccino
                water_total -= water_cappuccino
                milk_total -= milk_cappuccino
                coffee_total -= coffee_cappuccino
                resources["water"] = water_total
                resources["coffee"] = coffee_total
                resources["milk"] = milk_total
                change = total_money - cost_of_cappuccino
                print("Here is your cappuccino!")
                print(f"Here is your change! ${change}")
                coffee_choice = input("What would you like to have? Espresso/Latte/Cappuccino: ").lower()
                if coffee_choice == "report":
                    print(f"Water in the machine = {resources["water"]}ml")
                    print(f"Milk in the machine = {resources["milk"]}ml")
                    print(f"Coffee in the machine = {resources["coffee"]}g")
                    print(f"Money in the machine = ${resources["money"]}")
                elif coffee_choice == "off":
                    game_over = True
            else:
                print("Not enough resources")
                game_over = True
        else:
            print("Not enough money entered. Money refunded.")
            game_over = True

    elif coffee_choice == "report":
        print(f"Water in the machine = {resources["water"]}ml")
        print(f"Milk in the machine = {resources["milk"]}ml")
        print(f"Coffee in the machine = {resources["coffee"]}g")
        print(f"Money in the machine = ${resources["money"]}")

    elif coffee_choice == "off":
        game_over = True