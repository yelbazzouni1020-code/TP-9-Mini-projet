import sqlite3
from models import Produit, Client
from sqlite_dao import SQLiteDAO


def menu():
    dao = None

    try:
        print("1. SQLite")
        print("2. MySQL")
        choix = input("Choisir la base : ")

        if choix == "1":
            dao = SQLiteDAO()

        elif choix == "2":
            from mysql_dao import MySQLDAO
            dao = MySQLDAO()

        else:
            print("Choix invalide")
            return

        while True:
            print("\n1. Ajouter un produit")
            print("2. Ajouter un client")
            print("3. Lister les produits")
            print("4. Lister les clients")
            print("5. Rechercher un client")
            print("6. Modifier le prix")
            print("0. Quitter")

            choix = input("Votre choix : ")

            if choix == "1":
                nom = input("Nom du produit : ")
                prix = float(input("Prix : "))
                p = Produit(None, nom, prix)
                dao.ajouter_produit(p)
                print("Produit ajouté")

            elif choix == "2":
                nom = input("Nom du client : ")
                email = input("Email : ")
                c = Client(None, nom, email)
                dao.ajouter_client(c)
                print("Client ajouté")

            elif choix == "3":
                for p in dao.lister_produits():
                    print(p)

            elif choix == "4":
                for c in dao.lister_clients():
                    print(c)

            elif choix == "5":
                email = input("Email : ")
                c = dao.rechercher_client(email)

                if c:
                    print(c)
                else:
                    print("Client introuvable")

            elif choix == "6":
                id = int(input("ID du produit : "))
                prix = float(input("Nouveau prix : "))
                dao.modifier_prix(id, prix)
                print("Prix modifié")

            elif choix == "0":
                break

            else:
                print("Choix invalide")

    except (sqlite3.Error, ValueError, ImportError) as e:
        print("Erreur :", e)

    except Exception as e:
        print("Erreur de base de données :", e)

    finally:
        if dao:
            dao.fermer()


menu()