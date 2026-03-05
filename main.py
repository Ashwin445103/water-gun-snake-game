import random
'''
 1 for snake
 -1 for water 
 0 for gun

'''

# computer=-1
computer=random.choice([-1,0,1])
youstr=input("Enter your choice: ")
youDict={"s":1 ,"w":-1, "g":0}

reverseDict={1:"snake",-1:"water",0:"gun"}

you=youDict[youstr]

#By now we have two varialble you and computer
print(f"You chose: {reverseDict[you]} \n Computer chose: {reverseDict[computer]}")

if(computer==you):
  print("Match draw")

else:
  if(computer==-1 and you== 1):
    print("you win")
  elif(computer==-1 and you== 0):
    print("you lose")
  elif(computer==1 and you== -1):
    print("you lose")
  elif(computer==1 and you== 0):
    print("you win")
  elif(computer==0 and you== 1):
    print("you lose")
  elif(computer==0 and you== -1):
    print("you win")
  else:
    print("Somthing went wrong")
    

    
  
