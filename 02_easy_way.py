import random
''' 
1 for rock
-1 for paper
0 for scissor
'''

computer = random.choice([-1,0,1])
youstr = input("Enter your Choice: ")
youDict = {"r":1, "p":-1, "s":0}
reverseDict = {1:"Rock", -1:"Paper", 0:"Scissor"}
you = youDict[youstr]

you = youDict[youstr]

#By now we have 2 numbers (variables), you and computer

print(f"You chose {reverseDict[you]}\nComputer chose {reverseDict[computer]}")

if (computer == you):
    print("It's a Draw!")

else:
    if((computer - you)== -1 or (compputer - you) == 2 ):
     print("You Win")
    
    else:
        print("You lose")



#else:
    #if(computer ==-1 and you ==1 ): -2
     #print("You Lose!")

    #elif(computer ==-1 and you ==0): -1
     #print("You win!")

    #elif(computer ==1 and you ==-1): 2
     #print("You win!")

    #elif(computer ==1 and you ==0): 1
     #print("You Lose!")

    #elif(computer ==0 and you ==-1): 1
     #print("You lose!")

    #elif(computer ==0 and you ==1): -1
      #print("You win!")



 
