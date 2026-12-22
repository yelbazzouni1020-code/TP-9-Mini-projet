import sqlite3
from models import Produit, Client


class SQLiteDAO:
    def __init__(self):
        self.conn = sqlite3.connect("boutique.db")
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS produits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT,
            prix REAL
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS clients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT,
            email TEXT
        )
        """)

        self.conn.commit()

    def ajouter_produit(self, produit):
        self.cursor.execute(
            "INSERT INTO produits (nom, prix) VALUES (?, ?)",
            (produit.nom, produit.prix)
        )
        self.conn.commit()

    def ajouter_client(self, client):
        self.cursor.execute(
            "INSERT INTO clients (nom, email) VALUES (?, ?)",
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
            "SELECT * FROM clients WHERE email = ?", (email,)
        )
        ligne = self.cursor.fetchone()

        if ligne:
            return Client(*ligne)

        return None

    def modifier_prix(self, id, prix):
        self.cursor.execute(
            "UPDATE produits SET prix = ? WHERE id = ?",
            (prix, id)
        )
        self.conn.commit()

    def fermer(self):
        self.conn.close()