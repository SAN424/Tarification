"""
age=35
if age>=30:
    print("Adult ticket: 15 FCFA")
print("Enjoy your movie")

###################################
age= int(input("How old are you? "))
if age >= 30:
    print("Adult ticket: 15 FCFA")
elif age < 10:
    print("Child price: 10 FCFA")
elif age >= 65:
    print("Senior\'s ticket: € 5")
else:
    print("Adult\'s ticket: 25 FCFA")
print("Enjoy your movie")

"""

item=input("Item: ")
price=float(input("Price: "))
quantity=int(input("quantity: "))

Total= quantity * price

age=int(input("How old are you ?"))
day= input("what day is it ? ").strip().lower()

##############################################
# Tarification selon l'âge
##############################################
if age < 9:
    Total = Total - 5
    
elif age < 13:
    Total = Total -3
    
elif age < 30:
    Total = Total - 1

else: Total = Total + 1
    
##############################################
# Promotion selon le jour
##############################################

if day=="Tuesday" or day=="Saturday":
    Total= Total - 2
    print("You get free sugar!")

##############################################
# Eviter les montants négatifs
##############################################

Total = max(0, Total)

print(f"Your ticket for {item} is {Total: .2f} FCFA")


print(f"Your ticket is {Total: } FCFA")

