nombre=float(input("Entrer un  nombre :"))
nombre2=float(input("Entrer un autre  nombre :"))
operation=str(input("Choisir une operation (+) , (-) , (*) or (/) : "))
if operation == "+" :
    result = nombre + nombre2 
    print(f"le resultat de {nombre} + {nombre2} = {result}")
elif operation == "-" :
    result = nombre - nombre2 
    print(f"le resultat de {nombre} - {nombre2} = {result}")
elif operation == "*" :
    result = nombre * nombre2 
    print(f"le resultat de {nombre} * {nombre2} = {result}")
elif operation == "/" :
    if nombre2 != 0:
        result = nombre / nombre2 
        print(f"le resultat de {nombre} / {nombre2} = {result}")
    else:
        print("Erreur : Division par zéro n'est pas autorisée.")
else:
    print("Operation invalide. Veuillez choisir +, -, * ou /.")