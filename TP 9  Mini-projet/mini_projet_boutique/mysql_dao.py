# =========================
# mysql_dao.py
# =========================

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
        self._creer_tables()

    def _creer_tables(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS produit (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nom VARCHAR(100),
            prix FLOAT
        )
        """)
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS client (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nom VARCHAR(100),
            email VARCHAR(100) UNIQUE
        )
        """)
        self.conn.commit()

    # -------- PRODUITS --------
    def ajouter_produit(self, nom, prix):
        self.cursor.execute(
            "INSERT INTO produit (nom, prix) VALUES (%s, %s)",
            (nom, prix)
        )
        self.conn.commit()

    def lister_produits(self):
        self.cursor.execute("SELECT * FROM produit")
        return [Produit(*row) for row in self.cursor.fetchall()]

    def modifier_prix(self, id_produit, nouveau_prix):
        self.cursor.execute(
            "UPDATE produit SET prix=%s WHERE id=%s",
            (nouveau_prix, id_produit)
        )
        self.conn.commit()

    # -------- CLIENTS --------
    def ajouter_client(self, nom, email):
        self.cursor.execute(
            "INSERT INTO client (nom, email) VALUES (%s, %s)",
            (nom, email)
        )
        self.conn.commit()

    def lister_clients(self):
        self.cursor.execute("SELECT * FROM client")
        return [Client(*row) for row in self.cursor.fetchall()]

    def chercher_client_par_email(self, email):
        self.cursor.execute(
            "SELECT * FROM client WHERE email=%s",
            (email,)
        )
        row = self.cursor.fetchone()
        return Client(*row) if row else None

    def fermer(self):
        self.conn.close()
