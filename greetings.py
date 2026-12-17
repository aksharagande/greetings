print("Hello! I am AI Bot.May I know what is your name?: ")
name=input()
print(f"Nice to meet you ,{name}")
print("How are you feeling today?(good/bad):")
mood=input().lower()
if mood=="good":
    print("Good to hear about that")
elif mood=="bad":
    print("Sorry to hear that.Hope things get well soon")
else:
    print("I understand, it is sometimes hard to put your feelings into your words.")

print(f"We had a nice talk,Goodbye {name}")