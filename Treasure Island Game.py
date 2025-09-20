print("welcome to tresure game")
choice1=input("press left or right")
if choice1=="left":
    print("your going to next level")
    choice2=input("press swim or wait")
    if  choice2=="wait":
        print("your going to next level")
        choice3=input("press any one button to continue red ,yellow or blue ")
    elif choice2=="swim":
        print("game over ,you drowned in well")

    if choice3=="red":
            print("game over , you caught in fire")
    elif choice3=="yellow":
            print("your winner of this game ,you are a goat")
    elif choice3=="blue":
            print("game over, the blue monstet eaten you")
elif choice1=="right":
    print("died by fall in dinosure mouth")
else:
    print("you enterd a wrong out put ")
