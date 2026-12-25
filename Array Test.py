import random

# ==========================================================
# Values and Variables
# ==========================================================

day = 1
times = ["Morning", "Noon", "Evening", "Night"]
clock = 0
money = 0
#event_num = random.randint(0, 5)

play = True #Debugging purposes

#print(times[clock])  # Slot 2 prints "Evening"

# ==========================================================
# Add and take out
# ==========================================================
bag = ["phone"]
bag.append("coffee")
#if "coffee" in bag:
#    print("You have coffee to gift Ella!")

# ==========================================================
# The Main Idea
# ==========================================================
events = ["Found 1$ (Money is money)", "Found 10$ (Lucky!)", "A rainstorm passed by.", "A quiet walk", "You saw a god like creature. (Asha the cat)", "You wasted your time."]
#print(random.choice(events))

def money_event(current_money, pick):
    if pick == 0:
        current_money = current_money + 1
        return current_money
    elif pick == 1:
        current_money = current_money + 10
        return current_money
    else:
        current_money = current_money + 0
        return current_money

while play == True:
    print()
    print(f"Day: {day}  |   Money: {money}$")
    print(f"Time: {times[clock]}")
    day_event = input().strip()
    if day_event == "":
        event_num = random.randint(0, 5)
        print(f"Event: {events[event_num]}")
        clock = clock + 1
        money = money_event(money, event_num)
        if clock == 4:
            print("You slept.")
            clock = 0
            day = day + 1
    else:
        print("Type: 'Enter'")
        continue

# ==========================================================
# Debug
# ==========================================================
#print(money)
#print(f"Event: {events[event_num]}")
#print(event_num)
#money = money_event(money)

#print(money)