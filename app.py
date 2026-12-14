from flask import Flask, render_template, jsonify
import requests
import sqlite3
from config import Config

monSite = Flask(__name__)

# Ci-dessous : "Flask, prends toutes les variables dans la classe Config 
# et ajoute-les à la configuration de mon monSite"
monSite.config.from_object(Config) 

# Creer le fichier automatiquement
def get_db():
    return sqlite3.connect(monSite.config["DATABASE"])

# Connexion à la DB SQLite
@monSite.route("/route_vers_ma_db")
def index():
    db = get_db()

    cursor = db.cursor()
    cursor.execute("""
            SELECT * FROM jeux_video WHERE annee = 2015
        """)

    datas = cursor.fetchall()

    db.commit()
    db.close()

    return str(datas)






    # cursor.executescript("""
    #     CREATE TABLE IF NOT EXISTS jeux_video (
    #         id INTEGER PRIMARY KEY,
    #         titre VARCHAR(100),
    #         annee INT,
    #         genre VARCHAR(50),
    #         statut VARCHAR(30),
    #         note INT
    #     );
    # """);
    
    # Insertion d'un utilisateur
    # cursor.execute("""
    #     INSERT INTO jeux_video (titre, annee, genre, statut, note)
    #     VALUES (?, ?, ?, ?, ?)
    # """, ("Portal 2", "2011", "Réflexion", "Terminé", 100))

    # Récupération des utilisateurs
    # cursor.execute("SELECT * FROM jeux_video")





# # Connexion à la DB MySQL
# -> Installer : pip install mysql-connector-python
# monSite.config.from_object(Config) # "Flask, prends toutes les variables dans la classe Config et ajoute-les à la configuration de mon monSitelication"

# def get_db():
#     return mysql.connector.connect(
#         host=monSite.config["MYSQL_HOST"],
#         user=monSite.config["MYSQL_USER"],
#         password=monSite.config["MYSQL_PASSWORD"],
#         database=monSite.config["MYSQL_DATABASE"]
#     )

# @monSite.route("/route_db")
# def index():
#     db = get_db()
#     cursor = db.cursor()

#     cursor.execute("SELECT * FROM utilisateurs")
#     resultats = cursor.fetchall()

#     cursor.close()
#     db.close()

#     return str(resultats)




# Page Principale
@monSite.route("/")
def homePage():
    return render_template("index.html")


@monSite.route("/catfacts")
def catfactsPage():
    return render_template("catfacts.html")

@monSite.route("/catfacts/api")
def get_catfacts():
    newCatFact = requests.get("https://catfact.ninja/fact").json()
    return jsonify(newCatFact)



@monSite.route("/pokeapi")
def pokeapiPage():
    return render_template("pokeapi.html")

@monSite.route("/pokeapi/api")
def get_pokeapi():
    newPkmn = requests.get("https://pokeapi.co/api/v2/pokemon/poliwrath").json()
    return jsonify(newPkmn)


@monSite.route("/creature")
def creaturePage():
    return render_template("creature.html")


monSite.run(debug=True, host="0.0.0.0", port=9876)