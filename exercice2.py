
contacts = []

while True:
    print("\n===== CARNET D'ADRESSES =====")
    print("1. Ajouter un contact")
    print("2. Afficher tous les contacts")
    print("3. Quitter")

    choix = input("Choisissez une option (1-3) : ")

    if choix == "1":
        nom = input("Entrez le nom du contact : ")
        contacts.append(nom)
        print("Contact ajouté avec succès !")

    elif choix == "2":
        if len(contacts) == 0:
            print("Aucun contact dans le carnet d'adresses")
        else:
            print("\nListe des contacts :")
            for index, contact in enumerate(contacts, start=1):
                print(f"{index}. {contact}")

    elif choix == "3":
        print("Au revoir !")
        break

    else:
        print("Choix invalide. Veuillez réessayer")