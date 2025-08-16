admins=["Ahmed","khaled","mohammed","hamad","aziz"]
#tasting code
name=input("Enter your name : ")
if name in admins:
  print(f"welcome {name} you are admin ")
  option=input("choose Update or remove your name: ").strip().lower()
  if option == "Update":
    theNewname=input("Enter the new name you want to added?")
    admins.remove(name)
    admins.append(theNewname)
    # admins.insert(admins.index(name),theNewname)
    print(admins)
    print(f"your new name is {theNewname}")
  elif option=="remove":
    removename=input("Enter the name you need to remove : ")
    admins.remove(removename)
    print(admins)
  else:
    print("wrong choosed")
    
else:
  print("you are not admin")
  choose=input("would you like to be admin answer yes or no or the first letter: ")
  if choose=="yes"or choose=="y":
  
    admins.append(name)
    print("your name is added ")
    print(admins)
  elif choose=="no"or choose=="n":
    print("Thank you!")
  else:
    print("wrong choosed")
    
    
  

    
