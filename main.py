# Partie 4 : tuple des filières existantes
FILIERES_EXISTANTES = ("GELO", "SRT", "DevWeb")

# Partie 5 : liste des étudiants
etudiants = []

matricules = []
noms = []
prenoms = []
ages = []
filieres = []

def ajouter_etudiant():
    matricule = input("Matricule : ").strip()
    nom = input("Nom : ").strip()
    prenom = input("Prénom : ").strip()
    age_saisi = input("Âge : ").strip()

    print("\nFilières disponibles :")
    for f in FILIERES_EXISTANTES:
        print("-", f)
    print("Nombre de filières :", len(FILIERES_EXISTANTES))
    filiere = input("Filière : ").strip()

    if not age_saisi.isdigit():
        print("Erreur : l'âge doit être un nombre.")
        return
    age = int(age_saisi)

    if age < 16:
        print("Erreur : l'âge doit être supérieur ou égal à 16 ans.")
        return

    if matricule in matricules:
        print("Erreur : ce matricule existe déjà.")
        return

    if filiere not in FILIERES_EXISTANTES:
        print("Erreur : cette filière n'existe pas.")
        return

    matricules.append(matricule)
    noms.append(nom.upper())
    prenoms.append(prenom.capitalize())
    ages.append(age)
    filieres.append(filiere)

    # Partie 3 : dictionnaire pour stocker les infos de l'étudiant
    etudiant = {
        "matricule": matricule,
        "nom": nom.upper(),
        "prenom": prenom.capitalize(),
        "age": age,
        "filiere": filiere
    }

    # Partie 5 : chaque ajout est enregistré dans la liste
    etudiants.append(etudiant)

    print("\nÉtudiant enregistré avec succès !")

    print("-" * 40)
    print(f"Matricule : {matricule}")
    print(f"Nom       : {nom.upper()}")
    print(f"Prénom    : {prenom.capitalize()}")
    print(f"Âge       : {age} ans")
    print(f"Filière   : {filiere}")
    print("-" * 40)

choix = ""
while choix != "7":
    print("\n" + "=" * 40)
    print("        GESTION DES ETUDIANTS")
    print("=" * 40)
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    print("=" * 40)
    choix = input("Votre choix : ").strip()

    if choix == "1":
        nombre_saisi = input("Combien d'étudiants voulez-vous ajouter ? ").strip()
        if not nombre_saisi.isdigit() or int(nombre_saisi) < 1:
            print("Erreur : entrez un nombre valide.")
        else:
            for i in range(int(nombre_saisi)):
                print(f"\n--- Étudiant {i + 1} ---")
                ajouter_etudiant()

    elif choix == "2":
        if len(etudiants) == 0:
            print("Aucun étudiant enregistré.")
        else:
            for e in etudiants:
                print(f"{e['matricule']} | {e['nom']} {e['prenom']} | {e['age']} ans | {e['filiere']}")
            print("Nombre total d'étudiants :", len(etudiants))

            # 11g : trier selon un critère choisi
            reponse = input("\nTrier la liste ? (o/n) : ").strip().lower()
            if reponse == "o":
                print("Trier par : 1. nom  2. âge  3. matricule")
                critere_choisi = input("Critère : ").strip()
                if critere_choisi == "1":
                    critere = "nom"
                elif critere_choisi == "2":
                    critere = "age"
                elif critere_choisi == "3":
                    critere = "matricule"
                else:
                    critere = ""
                    print("Critère invalide.")

                if critere != "":
                    # copie de la liste pour ne pas changer l'ordre d'origine
                    etudiants_tries = etudiants[:]
                    n = len(etudiants_tries)
                    for i in range(n - 1):
                        for j in range(n - 1 - i):
                            if etudiants_tries[j][critere] > etudiants_tries[j + 1][critere]:
                                etudiants_tries[j], etudiants_tries[j + 1] = etudiants_tries[j + 1], etudiants_tries[j]

                    print(f"\nListe triée par {critere} :")
                    for e in etudiants_tries:
                        print(f"{e['matricule']} | {e['nom']} {e['prenom']} | {e['age']} ans | {e['filiere']}")

    elif choix == "3":
        print("\n1. Rechercher par matricule")
        print("2. Afficher un étudiant par son indice")
        print("3. Vérifier si un étudiant est dans la liste")
        sous_choix = input("Votre choix : ").strip()

        if sous_choix == "1":
            # 11d : recherche par matricule
            recherche = input("Matricule recherché : ").strip()
            trouve = False
            for e in etudiants:
                if e["matricule"] == recherche:
                    print("Étudiant trouvé :")
                    print(f"{e['matricule']} | {e['nom']} {e['prenom']} | {e['age']} ans | {e['filiere']}")
                    trouve = True
            if not trouve:
                print("Aucun étudiant avec ce matricule.")

        elif sous_choix == "2":
            # 11e : afficher par indice
            indice_saisi = input("Indice dans la liste (0 pour le premier) : ").strip()
            if not indice_saisi.isdigit():
                print("Erreur : l'indice doit être un nombre.")
            else:
                indice = int(indice_saisi)
                if indice < len(etudiants):
                    e = etudiants[indice]
                    print(f"{e['matricule']} | {e['nom']} {e['prenom']} | {e['age']} ans | {e['filiere']}")
                else:
                    print("Indice invalide : il n'y a que", len(etudiants), "étudiant(s).")

        elif sous_choix == "3":
            # 11f : vérifier l'appartenance à la liste
            recherche = input("Matricule à vérifier : ").strip()
            if recherche in matricules:
                print("Cet étudiant appartient à la liste.")
            else:
                print("Cet étudiant n'est pas dans la liste.")

        else:
            print("Choix invalide.")

    elif choix in ["4", "5", "6"]:
        print("Fonctionnalité à venir.")
    elif choix == "7":
        print("Au revoir !")
    else:
        print("Choix invalide, entrez un nombre entre 1 et 7.")