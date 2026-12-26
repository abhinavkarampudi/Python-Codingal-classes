# ================================
# MY DAILY MOOD ADVISOR
# ================================
import datetime
# PART 1 - USER INPUT

name = input("Enter your name: ")
mood = input("How are you feeling? happy/sad/tired/stressed/excited/angry/bored/confident/nervous/calm: ")
energy = int(input("Enter your energy level from 1 to 10: "))
sleep = float(input("How many hours did you sleep? "))
activity = input("What is your favourite activity? ")
weather = input("How is the weather today? ")
water = int(input("How many glasses of water did you drink? "))

# PART 2 - ADDITIONAL DATA

is_student = True
needs_break = False
daily_goal = "Complete my tasks"
motivation = 9

# PART 3 - IF STATEMENT

if energy < 3:
    print("Alert: Your energy seems low today. Take some rest.")

# PART 4 - IF ELSE STATEMENT

if energy >= 5:
    print("You have enough energy to do something productive!")
else:
    print("Take it slow today.")

# PART 5 - IF ELIF ELSE STATEMENT

if mood == "happy":
    advice = "Keep spreading your positive energy!"
elif mood == "sad":
    advice = "Talk to someone you trust."
elif mood == "tired":
    advice = "Take a break and get some rest."
elif mood == "stressed":
    advice = "Try deep breathing and organize your tasks."
elif mood == "excited":
    advice = "Use your excitement to try something creative!"
elif mood == "angry":
    advice = "Pause for a moment and give yourself time to calm down."
elif mood == "bored":
    advice = "Try a new hobby or interesting activity."
elif mood == "confident":
    advice = "Believe in yourself and work towards your goals!"
elif mood == "nervous":
    advice = "Take things one step at a time."
elif mood == "calm":
    advice = "Enjoy the peaceful moment!"
else:
    advice = "Every mood is okay. Take care of yourself!"

# PART 6 - EXTRA CONDITIONS

if sleep < 6:
    print("Reminder: Try to maintain a regular sleep routine.")

if water < 5:
    print("Reminder: Remember to drink water throughout the day.")

if weather == "rainy":
    print("Enjoy the rainy weather!")
elif weather == "sunny":
    print("Have a wonderful sunny day!")

# PART 7 - DATETIME MODULE


today = datetime.datetime.now()

# PART 8 - FINAL OUTPUT

print("\n================================")
print("       DAILY MOOD ADVISOR")
print("================================")

print("Name:", name)
print("Mood:", mood)
print("Energy Level:", energy, "/10")
print("Hours of Sleep:", sleep)
print("Favourite Activity:", activity)
print("Weather:", weather)
print("Glasses of Water:", water)

print("--------------------------------")
print("       PERSONAL REPORT")
print("--------------------------------")

print("Are you a student?", is_student)
print("Daily Goal:", daily_goal)
print("Motivation Level:", motivation)
print("Need a Break:", needs_break)

print("--------------------------------")
print("       YOUR DAILY ADVICE")
print("--------------------------------")

print("Advice:", advice)
print("Date and Time:", today)

print("--------------------------------")
print("Thank you for using Daily Mood Advisor!")
print("Have a wonderful day,", name, "!")
print("================================")
