-- Base de données : patisserie
-- Compatible avec MySQL

CREATE DATABASE IF NOT EXISTS patisserie;
USE patisserie;

-- Table Utilisateur (update Role ENUM)
DROP TABLE IF EXISTS Utilisateur;
CREATE TABLE IF NOT EXISTS Utilisateur (
    ID_User INT AUTO_INCREMENT PRIMARY KEY,
    Login VARCHAR(100) NOT NULL UNIQUE,
    Password VARCHAR(255) NOT NULL,
    Role ENUM('client', 'admin') NOT NULL
);

-- Table Client
CREATE TABLE IF NOT EXISTS Client (
    ID_Client INT AUTO_INCREMENT PRIMARY KEY,
    ID_User INT NOT NULL,
    Nom VARCHAR(100) NOT NULL,
    Prenom VARCHAR(100),
    Adresse VARCHAR(255),
    Telephone VARCHAR(20),
    Email VARCHAR(100),
    FOREIGN KEY (ID_User) REFERENCES Utilisateur(ID_User)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

-- Table Produit
CREATE TABLE IF NOT EXISTS Produit (
    ID_Produit INT AUTO_INCREMENT PRIMARY KEY,
    Nom_Produit VARCHAR(100) NOT NULL,
    Prix DECIMAL(10,2) NOT NULL,
    Categorie ENUM('Sucré', 'Salé') NOT NULL,
    Stock INT DEFAULT 0,
    Description TEXT
);

-- Table Commande
CREATE TABLE IF NOT EXISTS Commande (
    ID_Commande INT AUTO_INCREMENT PRIMARY KEY,
    Date_Commande DATETIME NOT NULL,
    Montant_Total DECIMAL(10,2),
    Remise DECIMAL(5,2) DEFAULT 0,
    Mode_Paiement VARCHAR(50),
    ID_Client INT,
    FOREIGN KEY (ID_Client) REFERENCES Client(ID_Client)
        ON DELETE SET NULL
        ON UPDATE CASCADE
);

-- Table Contenir (relation Commande <-> Produit)
CREATE TABLE IF NOT EXISTS Contenir (
    ID_Commande INT,
    ID_Produit INT,
    Quantite INT NOT NULL,
    PRIMARY KEY (ID_Commande, ID_Produit),
    FOREIGN KEY (ID_Commande) REFERENCES Commande(ID_Commande)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    FOREIGN KEY (ID_Produit) REFERENCES Produit(ID_Produit)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

-- Table Admin
DROP TABLE IF EXISTS Admin;
CREATE TABLE IF NOT EXISTS Admin (
    ID_Admin INT AUTO_INCREMENT PRIMARY KEY,
    ID_User INT NOT NULL,
    Nom VARCHAR(100) NOT NULL,
    Prenom VARCHAR(100),
    Telephone VARCHAR(20),
    FOREIGN KEY (ID_User) REFERENCES Utilisateur(ID_User)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);


