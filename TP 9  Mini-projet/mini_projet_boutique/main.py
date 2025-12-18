# =========================
# main.py
# =========================

from sqlite_dao import SQLiteDAO
# from mysql_dao import MySQLDAO

def menu():
    print("""
1. Ajouter produit
2. Lister produits
3. Modifier prix produit
4. Ajouter client
5. Lister clients
6. Chercher client par email
0. Quitter
""")


def main():
    # Choisir la base ici
    dao = SQLiteDAO()
    # dao = MySQLDAO()

    while True:
        menu()
        choix = input("Choix : ")

        try:
            if choix == "1":
                nom = input("Nom produit : ")
                prix = float(input("Prix : "))
                dao.ajouter_produit(nom, prix)

            elif choix == "2":
                for p in dao.lister_produits():
                    print(p)

            elif choix == "3":
                idp = int(input("ID produit : "))
                prix = float(input("Nouveau prix : "))
                dao.modifier_prix(idp, prix)

            elif choix == "4":
                nom = input("Nom client : ")
                email = input("Email : ")
                dao.ajouter_client(nom, email)

            elif choix == "5":
                for c in dao.lister_clients():
                    print(c)

            elif choix == "6":
                email = input("Email : ")
                client = dao.chercher_client_par_email(email)
                print(client if client else "Client introuvable")

            elif choix == "0":
                dao.fermer()
                break

        except Exception as e:
            print("Erreur :", e)


if __name__ == "__main__":
    main()
