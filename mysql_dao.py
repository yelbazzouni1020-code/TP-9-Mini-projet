import mysql.connector
from models import Produit, Client


class MySQLDAO:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="boutique"
        )
        self.cursor = self.conn.cursor()

    def ajouter_produit(self, produit):
        self.cursor.execute(
            "INSERT INTO produits (nom, prix) VALUES (%s, %s)",
            (produit.nom, produit.prix)
        )
        self.conn.commit()

    def ajouter_client(self, client):
        self.cursor.execute(
            "INSERT INTO clients (nom, email) VALUES (%s, %s)",
            (client.nom, client.email)
        )
        self.conn.commit()

    def lister_produits(self):
        self.cursor.execute("SELECT * FROM produits")
        return [Produit(*ligne) for ligne in self.cursor.fetchall()]

    def lister_clients(self):
        self.cursor.execute("SELECT * FROM clients")
        return [Client(*ligne) for ligne in self.cursor.fetchall()]

    def rechercher_client(self, email):
        self.cursor.execute(
            "SELECT * FROM clients WHERE email = %s", (email,)
        )
        ligne = self.cursor.fetchone()

        if ligne:
            return Client(*ligne)

        return None

    def modifier_prix(self, id, prix):
        self.cursor.execute(
            "UPDATE produits SET prix = %s WHERE id = %s",
            (prix, id)
        )
        self.conn.commit()

    def fermer(self):
        self.cursor.close()
        self.conn.close()