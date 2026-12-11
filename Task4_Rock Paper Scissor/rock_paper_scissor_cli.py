import random
print("======ROCK👊_PAPER👋_SCISSOR✂======")
choices=["rock","paper","scissor"]
p_score=0
c_score=0
draw=0
while True:
    computer=random.choice(choices)
    player=input("Enter rock,paper or scissor :").lower()
    while player not in choices:
        print("Invalid input! Try again")
        player=input("Enter rock,paper or scissor :").lower()
    print("Your choice :",player)
    print("Computer choice :",computer)
    if player==computer:
        print("It's a Draw!")
        draw+=1
    elif (player=="rock" and computer=="scissor")or(player=="paper" and computer=="rock")or(player=="scissor" and computer=="paper"):
        print("Congratulations,You won❕❕")
        p_score+=1
    else:
        c_score+=1
        print("Computer wins!Better luck next time")
    print("\n------ SCOREBOARD ------")
    print("Player Score:", p_score)
    print("Computer Score:", c_score)
    print("Draws:", draw)
    print("------------------------")
    while True:
        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again == "yes":
            break
        elif play_again == "no":
            print("Hope you Enjoyed it!,See you again :)")
            break
        else:
            print("Invalid input! Please Enter 'yes' or 'no'.")
    if play_again=="no":
        break
            
    
