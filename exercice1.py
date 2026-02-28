age = int(input("Entrer votre age : "))
if age < 0 or age > 130 : 
    print(" age impossible ")
elif age >= 0 and  age <=12 :
    print("vous ete enfant ")
elif age > 12 and age <= 17 :
    print("vous ete adolescent ")
elif age > 17 and age <=64 :
    print("vous ete adulte ")
else:
    print("vous ete senior ")