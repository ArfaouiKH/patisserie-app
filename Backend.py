# Backend.py
import mysql.connector

# Configuration de la connexion
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'patisserie',
}

def create_connection():
    return mysql.connector.connect(**DB_CONFIG)

def check_credentials(username, password):
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT ID_User, Role FROM Utilisateur WHERE Login = %s AND Password = %s"
    cursor.execute(query, (username, password))
    
    user = cursor.fetchone()

    cursor.close()
    conn.close()

    return user

def get_all_commandes():
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT c.ID_Commande, c.Date_Commande, c.Montant_Total, c.Remise, c.Mode_Paiement, c.ID_Client,
               cl.Nom, cl.Prenom
        FROM Commande c
        LEFT JOIN Client cl ON c.ID_Client = cl.ID_Client
        ORDER BY c.Date_Commande DESC
    """
    cursor.execute(query)
    commandes = cursor.fetchall()
    cursor.close()
    conn.close()
    return commandes

def insert_commande(montant_total, remise, mode_paiement, id_client):
    conn = create_connection()
    cursor = conn.cursor()
    query = """
        INSERT INTO Commande (Date_Commande, Montant_Total, Remise, Mode_Paiement, ID_Client)
        VALUES (NOW(), %s, %s, %s, %s)
    """
    print(f"Inserting commande with total: {montant_total}, remise: {remise}, mode: {mode_paiement}, client ID: {id_client}")
    # If id_client is None, pass None (will be NULL in MySQL)
    cursor.execute(query, (montant_total, remise, mode_paiement, id_client if id_client else None))
    conn.commit()
    commande_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return commande_id

def insert_contenir(id_commande, id_produit, quantite):
    conn = create_connection()
    cursor = conn.cursor()
    query = """
        INSERT INTO Contenir (ID_Commande, ID_Produit, Quantite)
        VALUES (%s, %s, %s)
    """
    cursor.execute(query, (id_commande, id_produit, quantite))
    conn.commit()
    cursor.close()
    conn.close()

def get_all_products():
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    query = "SELECT * FROM Produit"
    cursor.execute(query)
    products = cursor.fetchall()
    cursor.close()
    conn.close()
    return products

def get_products_by_categorie(categorie):
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    query = "SELECT * FROM Produit WHERE Categorie = %s"
    cursor.execute(query, (categorie,))
    products = cursor.fetchall()
    cursor.close()
    conn.close()
    return products

def get_commande_details(id_commande):
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT
            c.ID_Commande,
            c.Date_Commande,
            c.Montant_Total,
            c.Remise,
            c.Mode_Paiement,
            cl.Nom,
            cl.Prenom,
            p.Nom_Produit,
            p.Prix,
            ct.Quantite
        FROM Commande c
        LEFT JOIN Client cl ON c.ID_Client = cl.ID_Client
        JOIN Contenir ct ON c.ID_Commande = ct.ID_Commande
        JOIN Produit p ON ct.ID_Produit = p.ID_Produit
        WHERE c.ID_Commande = %s
    """
    cursor.execute(query, (id_commande,))
    details = cursor.fetchall()
    cursor.close()
    conn.close()
    return details

def add_product(nom, prix, categorie, stock, desc):
    conn = create_connection()
    cursor = conn.cursor()
    query = "INSERT INTO Produit (Nom_Produit, Prix, Categorie, Stock, Description) VALUES (%s, %s, %s, %s, %s)"
    cursor.execute(query, (nom, prix, categorie, stock, desc))
    conn.commit()
    cursor.close()
    conn.close()

def add_user(login, password, nom, prenom, numero, role, adresse=None, email=None):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Utilisateur (Login, Password, Role) VALUES (%s, %s, %s)", (login, password, role))
    user_id = cursor.lastrowid
    if role == 'client':
        cursor.execute(
            "INSERT INTO client (ID_User, Nom, Prenom, Adresse, Telephone, Email) VALUES (%s, %s, %s, %s, %s, %s)",
            (user_id, nom, prenom, adresse, numero, email)
        )
    elif role == 'admin':
        cursor.execute(
            "INSERT INTO admin (ID_User, Nom, Prenom, Telephone) VALUES (%s, %s, %s, %s)",
            (user_id, nom, prenom, numero)
        )
    else:
        raise ValueError("Role must be 'client' or 'admin'")
    conn.commit()
    cursor.close()
    conn.close()

def get_all_clients():
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Client")
    clients = cursor.fetchall()
    cursor.close()
    conn.close()
    return clients

def get_commandes_by_client(id_client):
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Commande WHERE ID_Client = %s", (id_client,))
    commandes = cursor.fetchall()
    cursor.close()
    conn.close()
    return commandes

def get_client_id_by_user(id_user):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT ID_Client FROM Client WHERE ID_User = %s", (id_user,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    if row:
        return row[0]
    return None