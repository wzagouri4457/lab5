import copy


classe=[
["Alice", 20, 15.5],
["Eve", 19, 14.0],
["Charlie", 21, 16.5]
]
classe.sort(key=lambda ligne: ligne[2],reverse=True)
print ("Classe triée par note décroissante :")
for eleve in classe:
    print(eleve)
somme = 0
for eleve in classe:
    somme += eleve[2]
moyenne = somme / len(classe)
print(f"Note moyenne de la classe : {moyenne:.2f}")
nom = input("Entrez le nom de l'étudiant à rechercher : ")
resultat = next((eleve for eleve in classe if eleve[0] == nom), None)
if resultat:
    print(f"Étudiant trouvé : {resultat}")
else:
    print("Étudiant non trouvé.")
    classe_copie = copy.deepcopy(classe)
    classe_copie[0][2] = 18.0
    classe_dict = []
    for eleve in classe_copie:
        {
            "nom": eleve[0],
            "age": eleve[1],
            "note": eleve[2]
        }
    classe_dict . append({
        "nom": eleve[0],
        "age": eleve[1],
        "note": eleve[2]
    })
    print("Classe sous forme de dictionnaires :")
    for eleve_dict in classe_dict:
        print(eleve)