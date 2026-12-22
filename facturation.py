item=input("Article: ")
price=float(input("Prix: "))
quantity=int(input("Quantité: "))

Total= quantity * price

age=int(input("Quel âge avez-vous ?"))
day= input("Quel est le jour d'aujourd'hui ? ").strip().lower()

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

if day=="mardi" or day=="samedi":
    Total= Total - 2
    print("Vous avez un bonus de sucre!")

##############################################
# Eviter les montants négatifs
##############################################

Total = max(0, Total)

print(f"Le montant de vos {item} est €{Total: .2f}")



