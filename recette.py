from numpy import* 
from random import* 
# pyright: ignore[reportMissingImports]
recettes = {
    "casse-croute-thon-harissa": {
        "nom": "Casse-croûte thon harissa",
        "temps": 5,
        "calories": 200,
        "budget": "<5 DT",
        "difficulté": "facile",
        "type": "snack",
        "ingrédients": ["thon en boîte", "harissa", "pain tunisien", "huile d'olive", "olives (optionnel)"],
        "étapes": [
            "Mélanger le thon égoutté avec la harissa et un peu d'huile.",
            "Tartiner le mélange sur le pain.",
            "Ajouter olives si tu veux. Prêt en 5 min !"
        ],
        "image": "https://example.com/casse-croute-thon.jpg"
    },
    "ojja-au-thon": {
        "nom": "Ojja au thon",
        "temps": 20,
        "calories": 400,
        "budget": "5-8 DT",
        "difficulté": "moyen",
        "type": "plat",
        "ingrédients": ["thon", "oignons", "poivrons", "huile d'olive", "œufs", "tomates ou concentré", "harissa"],
        "étapes": [
            "Faire revenir oignons, poivrons et harissa dans l'huile.",
            "Ajouter thon et tomate.",
            "Casser les œufs dessus et cuire 5-7 min.",
            "Servir avec pain."
        ],
        "image": "https://example.com/ojja-thon.jpg"
    },
    "Lablabi-express": {
        "nom": "Lablabi express",
        "temps": 15,
        "calories": 350,
        "budget": "<5 DT",
        "difficulté": "facile",
        "type": "plat",
        "ingrédients": ["pois chiches en boîte", "bouillon cube", "harissa", "cumin", "huile d'olive", "pain dur","oeufs"],
        "étapes": [
            "Faire chauffer pois chiches avec bouillon cube, harissa et cumin.",
            "Ajouter un filet d'huile d'olive.",
            "Servir sur pain rassis."
        ],
        "image": "https://example.com/lablabi.jpg"
    },
    "Spaghetti-thon-harissa": {
        "nom": "Spaghetti au thon harissa",
        "temps": 15,
        "calories": 450,
        "budget": "5-8 DT",
        "difficulté": "moyen",
        "type": "plat",
        "ingrédients": ["spaghetti", "thon", "harissa", "huile d'olive","ail","persil"],
        "étapes": [
            "Cuire les spaghetti selon les instructions du paquet.",
            "Faire revenir ail et harissa dans l'huile.",
            "Ajouter thon et mélanger+persil.",
            "Servir le mélange sur les spaghetti."
        ],
        "image": "https://example.com/spaghetti-thon-harissa.jpg"
    },
    "Salade-tunisienne-thon":{
        "nom":"Salade tunisienne au thon",
        "temps":12,
        "calories":300,
        "budget":"<5 DT",
        "difficulté":"facile",
        "type":"salade",
        "ingrédients":["thon en boîte","tomates","concombre","oignon","olives","huile d'olive","citron"],
        "étapes":[
            "Couper tomates, concombre et oignon en dés.",
            "Mélanger avec thon égoutté et olives.",
            "Assaisonner avec huile d'olive et jus de citron."
        ],
    },
    "Yaourt-banane-miel":{
        "nom":"Yaourt à la banane et miel",
        "temps":3,
        "calories":150,
        "budget":"<5 DT",
        "difficulté":"facile",
        "type":"dessert",
        "ingrédients":["yaourt nature","banane","miel"],
        "étapes":[
            "Couper la banane en rondelles.",
            "Mélanger le yaourt avec les rondelles de banane.",
            "Ajouter un filet de miel sur le dessus."
        ],
    },
    "Chakchouka-tunisienne":{
        "nom":"Chakchouka tunisienne",
        "temps":15,
        "calories":400,
        "budget":"5-8 DT",
        "difficulté":"moyen",
        "type":"plat",
        "ingrédients":["2-3 tomates", "1-2 poivrons", "oignon", "2 œufs", "harissa", "huile d'olive", "sel/poivre/cumin"],
        "étapes":["Couper tomates, poivrons et oignon en petits morceaux.",
                "Faire revenir oignon + poivrons dans huile", 
                "ajouter tomates + harissa.",
                "Laisser mijoter 5-7 min",
                "casser œufs dessus ",
                "couvrir et cuire 5 min."],
        "image":"https://example.com/chakchouka.jpg"
    },
    "Salade-de-fruits-frais":{
        "nom":"Salade de fruits frais",
        "temps":10,
        "calories":120,
        "budget":"<5 DT",
        "difficulté":"facile",
        "type":"dessert",
        "ingrédients":["fruits de saison (ex: pomme, orange, banane, fraise)","jus de citron","miel (optionnel)"],
        "étapes":[
            "Couper les fruits en morceaux.",
            "Mélanger avec un peu de jus de citron pour éviter l'oxydation.",
            "Ajouter un filet de miel si tu veux plus de douceur."
        ],
    },
    "Brik-à-l'œuf":{
        "nom":"Brik à l'œuf",
        "temps":10,
        "calories":300,
        "budget":"<5 DT",
        "difficulté":"moyen",
        "type":"snack",
        "ingrédients":["feuille de brik","œuf","thon (optionnel)","persil","sel/poivre"],
        "étapes":[
            "Plier la feuille de brik en deux.",
            "Ajouter un œuf au centre, avec thon et persil si tu veux.",
            "Assaisonner avec sel et poivre.",
            "Plier en triangle et faire frire jusqu'à ce que ce soit doré."
        ],
        "image":"https://example.com/brik.jpg"
    },
    "Msemen-au-miel":{
        "nom":"Msemen au miel",
        "temps":20,
        "calories":250,
        "budget":"<5 DT",
        "difficulté":"moyen",
        "type":"dessert",
        "ingrédients":["msemen (crêpe feuilletée)","miel","beurre fondu"],
        "étapes":[
            "Faire chauffer le msemen dans une poêle.",
            "Badigeonner de beurre fondu.",
            "Servir avec du miel pour tremper."
        ],
        "image":"https://example.com/msemen.jpg"
    },
    "Tajine-légumes-oeufs":{
        "nom":"Tajine de légumes et œufs",
        "temps":25,
        "calories":350,
        "budget":"5-8 DT",
        "difficulté":"moyen",
        "type":"plat",
        "ingrédients":["pommes de terre","carottes","oignons","poivrons","2-3 œufs","harissa","huile d'olive","sel/poivre"],
        "étapes":[
            "Couper les légumes en morceaux.",
            "Faire revenir oignons + poivrons dans huile.",
            "Ajouter pommes de terre, carottes, harissa et un peu d'eau.",
            "Laisser mijoter 15 min jusqu'à ce que les légumes soient tendres.",
            "Casser les œufs dessus, couvrir et cuire 5 min."
        ],
        "image":"https://example.com/tajine.jpg"
    },
    "Mlawi-wrap-ftour":{
        "nom":"Mlawi wrap pour ftour",
        "temps":5,
        "calories":300,
        "budget":"<4 DT",
        "difficulté":"facile",
        "type":"snack",
        "ingrédients":["mlawi ou pain de mie","thon en boîte","harissa","huile d'olive","olives (optionnel)"],
        "étapes":[
            "Mélanger le thon égoutté avec la harissa et un peu d'huile.",
            "Tartiner le mélange sur le mlawi.",
            "Ajouter olives si tu veux. Prêt en 5 min !"
         ],
         "image": "https://example.com/mlawi-wrap.jpg"
    },
}
choix=int(input("Entrez ton choix:\n1. Afficher toutes les recettes\n2. Rechercher par calories\n3. Rechercher par budget\n4. Rechercher par difficulté\n5. Rechercher par type de plat\n6. Rechercher par ingrédient\n7. Afficher une recette spécifique\n8. Recette aléatoire du jour\n9. Quitter\n"))

if choix==1:
    for i in recettes:
        print(recettes[i]["nom"])
        print("Temps de préparation:", recettes[i]["temps"], "min")
        print("Calories:", recettes[i]["calories"], "kcal")
        print("Budget:", recettes[i]["budget"])
        print("Difficulté:", recettes[i]["difficulté"])
        print("Type:", recettes[i]["type"])
        print("Ingrédients:", ", ".join(recettes[i]["ingrédients"]))
        print("Étapes:")
        for idx, étape in enumerate(recettes[i]["étapes"], 1):
            print(f"  {idx}. {étape}")
if choix== 2:
    max=int(input("Entrez le nombre de calories maximum que vous souhaitez pour votre recette: "))
    print("\nRecettes correspondant à votre critère de calories:")
    for i in recettes:
        if recettes[i]["calories"] <= max:
            print(recettes[i]["nom"], "-", recettes[i]["calories"], "kcal")
if choix== 3:
    budget=input("Entrez votre budget (ex: <5 DT, 5-8 DT, >8 DT): ")
    print("\nRecettes correspondant à votre critère de budget:")
    for i in recettes:
        if recettes[i]["budget"] == budget:
            print(recettes[i]["nom"], "-", recettes[i]["budget"])
if choix== 4:
    difficulté=input("Entrez la difficulté souhaitée (facile, moyen, difficile): ")
    print("\nRecettes correspondant à votre critère de difficulté:")
    for i in recettes:
        if recettes[i]["difficulté"] == difficulté:
            print(recettes[i]["nom"], "-", recettes[i]["difficulté"])
if choix== 5:
    type_plat=input("Entrez le type de plat souhaité (snack, plat, dessert, salade): ")
    print("\nRecettes correspondant à votre critère de type de plat:")
    for i in recettes:
        if recettes[i]["type"] == type_plat:
            print(recettes[i]["nom"], "-", recettes[i]["type"])
if choix== 6:
    ingrédient=input("Entrez un ingrédient que vous souhaitez inclure dans votre recette: ")
    print("\nRecettes contenant l'ingrédient", ingrédient, ":")
    for i in recettes:
        if ingrédient in recettes[i]["ingrédients"]:
            print(recettes[i]["nom"], "-", ", ".join(recettes[i]["ingrédients"]))
if choix== 7:
    nom_recette=input("Entrez le nom de la recette que vous souhaitez afficher: ")
    if nom_recette in recettes:
        print(recettes[nom_recette]["nom"])
        print("Temps de préparation:", recettes[nom_recette]["temps"], "min")
        print("Calories:", recettes[nom_recette]["calories"], "kcal")
        print("Budget:", recettes[nom_recette]["budget"])
        print("Difficulté:", recettes[nom_recette]["difficulté"])
        print("Type:", recettes[nom_recette]["type"])
        print("Ingrédients:", ", ".join(recettes[nom_recette]["ingrédients"]))
        print("Étapes:")
        for idx, étape in enumerate(recettes[nom_recette]["étapes"], 1):
            print(f"  {idx}. {étape}")
    else:
        print("Recette non trouvée.")
if choix== 8:
    recette_aleatoire =choice(list(recettes.values()))
    print("Recette aléatoire du jour:")
    print(recette_aleatoire["nom"])
    print("Temps de préparation:", recette_aleatoire["temps"], "min")
    print("Calories:", recette_aleatoire["calories"], "kcal")
    print("Budget:", recette_aleatoire["budget"])
    print("Difficulté:", recette_aleatoire["difficulté"])
    print("Type:", recette_aleatoire["type"])
    print("Ingrédients:", ", ".join(recette_aleatoire["ingrédients"]))
    print("Étapes:")
    for idx, étape in enumerate(recette_aleatoire["étapes"], 1):
        print(f"  {idx}. {étape}")
if choix== 9:
    print("Au revoir!")
