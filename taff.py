.# Vérifier si une chaîne contient uniquement des lettres (sans chiffres)
def check_nom_prenom(texte):
    if texte == "":
        return False
    for c in texte:
        if not (("a" <= c <= "z") or ("A" <= c <= "Z") or c == " " or c == "-"):
            return False
    return True


# Vérifier si le cp est un entier dans un intervalle [min, max]
def check_cp(cp, min_cp=1, max_age=120):
    if not cp.isdigit():
        return False
    val = int(cp)
    return min_cp <= val <= max_cp


# Vérifier le format d'un email : xxx@xxx.xx
def check_email(email):
    if email.count("@") != 1:
        return False

    pos_arobase = email.find("@")
    if pos_arobase == 0:
        return False

    # il doit y avoir un point après @
    pos_point = email.rfind(".")
    if pos_point == -1:
        return False
    if pos_point < pos_arobase:
        return False

    # vérifier qu'il y a du texte avant et après le point
    if pos_point == len(email) - 1:
        return False

    return True


# Vérifier login :
# - uniquement en minuscules
# - pas de caractères spéciaux
# - pas d'espace
def check_login(login):
    if login == "":
        return False

    for c in login:
        if not ("a" <= c <= "z" ):
            return False
    return True


# Vérifier mot de passe :
# - longueur >= 8
# - contient au moins 1 majuscule
# - contient au moins 1 minuscule
# - contient au moins 1 chiffre
# - contient au moins 1 caractère spécial
def check_mot_de_passe(mdp):
    if len(mdp) < 8:
        return False

    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    for c in mdp:
        if "A" <= c <= "Z":
            has_upper = True
        elif "a" <= c <= "z":
            has_lower = True
        elif "0" <= c <= "9":
            has_digit = True
        else:
            has_special = True

    return has_upper and has_lower and has_digit and has_special


#  rapport d'erreurs
def encoder_utilisateur(login_existant=""):
    print("\n===== ENCODAGE UTILISATEUR =====")

    nom = input("Nom : ").strip()
    prenom = input("Prénom : ").strip()
    cp  = input("cp : ").strip()
    email = input("Email : ").strip()
    login = input("Login : ").strip()
    mdp = input("Mot de passe : ").strip()

    erreurs = ""

    # Contrôle nom
    if not check_nom_prenom(nom):
        erreurs += "- Nom invalide (lettres uniquement)\n"

    # Contrôle prénom
    if not check_nom_prenom(prenom):
        erreurs += "- Prénom invalide (lettres uniquement)\n"

    # Contrôle âge
    if not check_cp(cp, 1, 120):
        erreurs += "- cp invalide (doit être entre 1 et 120)\n"

    # Contrôle email
    if not check_email(email):
        erreurs += "- Email invalide (format xxx@xxx.xx)\n"

    # Contrôle login
    if not check_login(login):
        erreurs += "- Login invalide (minuscules + chiffres uniquement)\n"

    # Vérifier redondance login
    if login_existant != "" and login == login_existant:
        erreurs += "- Login déjà utilisé (redondance détectée)\n"

    # Contrôle mot de passe
    if not check_mot_de_passe(mdp):
        erreurs += "- Mot de passe invalide (>=8, maj, min, chiffre, spécial)\n"

    # Rapport final
    if erreurs != "":
        print("\n RAPPORT D'ERREURS :")
        print(erreurs)
        print("Veuillez corriger et recommencer.\n")
        return False, "", "", "", "", "", ""
    else:
        print("\n Encodage OK !")
        print("Informations enregistrées :")
        print("Nom :", nom)
        print("Prénom :", prenom)
        print("cp :", cp)
        print("Email :", email)
        print("Login :", login)
        print("Mot de passe : ******** (caché)")
        return True, nom, prenom, cp, email, login, mdp


# Programme principal
def main():
    print("=== PROGRAMME D'ENCODAGE UTILISATEUR ===")

    # 1er utilisateur
    ok1, nom1, prenom1, cp1, email1, login1, mdp1 = encoder_utilisateur()

    if not ok1:
        return

    # 2e utilisateur (option)
    choix = input("\nVoulez-vous encoder un 2e utilisateur ? (oui/non) : ").strip().lower()
    if choix == "oui":
        ok2, nom2, prenom2, cp2, email2, login2, mdp2 = encoder_utilisateur(login1)

        if not ok2:
            return
    # 3e uit
        print("\n Deux utilisateurs enregistrés avec succès !")
        print("Utilisateur 1 :", login1)
        print("Utilisateur 2 :", login2)
    else:
        print("\n Fin du programme. Un seul utilisateur enregistré.")


# Lancer le programme
main()
