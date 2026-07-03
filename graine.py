def generer_graine_groupe(nom_chef):
    nom_nettoye = nom_chef.upper().replace(" ", "")
    #si l'utilisateur entre le nom en miniscule et avec des espacace le code 
    #suprime cela
    graine = 0
    for index, caractere in enumerate(nom_nettoye):
        position = index + 1
        code_ascii = ord(caractere)
        graine += code_ascii * position
    return graine

# --- APPLICATION INTERACTIVE ---
# Le programme demande directement à l'utilisateur de taper le nom
nom_entre = input("Entrez le nom complet du chef de groupe : ")

# Calcul automatique
graine_finale = generer_graine_groupe(nom_entre)

print("\n--- RÉSULTAT ---")
print(f"Graine numérique obtenue : {graine_finale}")