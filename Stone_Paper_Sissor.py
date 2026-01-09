import random
print("Choose any of the option: stone,paper,scissor")
l=["stone","paper","scissor"]
while True:
    s_choice=random.choice(l)
    u_choice=input("Enter your choice: ")
    if u_choice==s_choice:
        print("It's a clash Opponent choosed:",s_choice)
        continue
    elif(s_choice=="stone" and u_choice=="scissor") or (s_choice=="paper" and u_choice=="stone") or (s_choice=="scissor" and u_choice=="paper"):
        print("You Lost Opponent choosed:",s_choice)
        continue
    elif(s_choice=="stone" and u_choice=="paper") or (s_choice=="paper" and u_choice=="scissor") or (s_choice=="scissor" and u_choice=="stone"):
        print("You Won Opponent choosed:",s_choice)
        continue
    else:
        print("Invalid Input")

