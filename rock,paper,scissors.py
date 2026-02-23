import random
options =[ "rock","paper","scissor"]
user_wins = 0 
computer_wins = 0 

while True:
    user_input = input("type rock\paper\scissor or Q to quit  ;  ").lower()
    if user_input == "q":
        break
    if user_input not in options :
       print("please type avalid option ")
       continue
   
    random_num = random.randint(0,2)
    computer_pick = options[random_num]
    print("computre picked",computer_pick + ".")
    
    if user_input =="rock"and computer_pick == "scissors":
        print("you won!")
        user_wins +=1
         
        
    elif user_input =="paper"and computer_pick == "rock":
        print("you won!")
        user_wins +=1
        
    elif user_input =="scissors"and computer_pick == "paper":
        print("you won!")
        user_wins +=1
        
    elif user_input == computer_pick:
        print(" its a tie!")
    else:
        print("you lost!")
        computer_wins +=1
        
print("You won", user_wins , "times.")
print("the computer won", computer_wins,"times.") 
print("Goodbye!")


 