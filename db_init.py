from pymongo import MongoClient  # noqa: I001
from config import CHARACTER_COLLECTION, MONSTER_COLLECTION,DB_NAME,ITEM_COLLECTION
client = MongoClient("mongodb://localhost:27017/")
db = client[DB_NAME]

def insert_characters():
    characters = db[CHARACTER_COLLECTION]
    characters.insert_many([
    {"name": "Bruno le Bodybuilder",     "hp": 40, "atk": 80, "defense": 14},
    {"name": "Clara la Crossfiteuse",    "hp": 100, "atk": 20, "defense": 12},
    {"name": "Max le Powerlifter",       "hp": 110, "atk": 28, "defense": 8},
    {"name": "Yanis le Yogi",            "hp": 90,  "atk": 18, "defense": 18},
    {"name": "Léa la Coach Cardio",      "hp": 85,  "atk": 22, "defense": 10},
    {"name": "Hugo l'Haltérophile",      "hp": 105, "atk": 26, "defense": 10},
    {"name": "Inès la Boxeuse",          "hp": 90,  "atk": 25, "defense": 9},
    {"name": "Rémi le Rameur",           "hp": 100, "atk": 21, "defense": 13},
    {"name": "Sofia la Reine du Pilates", "hp": 88,  "atk": 17, "defense": 17},
    {"name": "Kévin le Débutant",        "hp": 80,  "atk": 17, "defense": 11},
])


def insert_monsters():
    monsters = db[MONSTER_COLLECTION]
    monsters.insert_many([
    {"name": "La Courbature",                  "hp": 10, "atk": 5, "defense": 4,  "niveau": 5},
    {"name": "Les Pompes Enragées",            "hp": 50,  "atk": 17,  "defense": 7,  "niveau": 1},
    {"name": "L'Haltère Rouillée",             "hp": 50,  "atk": 15,  "defense": 10, "niveau": 1},
    {"name": "Le Burpee Maudit",               "hp": 55,  "atk": 19,  "defense": 5,  "niveau": 1},
    {"name": "Le Tapis de Course Emballé",     "hp": 60,  "atk": 18,  "defense": 6,  "niveau": 2},
    {"name": "Le Miroir Narcissique",          "hp": 65,  "atk": 17,  "defense": 12, "niveau": 2},
    {"name": "Le Vestiaire Puant",             "hp": 70,  "atk": 16,  "defense": 9,  "niveau": 2},
    {"name": "Le Squat Infernal",              "hp": 70,  "atk": 21,  "defense": 10, "niveau": 3},
    {"name": "La Traction Impossible",         "hp": 75,  "atk": 18,  "defense": 14, "niveau": 3},
    {"name": "Le Banc Possédé",                "hp": 85,  "atk": 20,  "defense": 13, "niveau": 3},
    {"name": "La Planche Éternelle",           "hp": 90,  "atk": 15,  "defense": 16, "niveau": 4},
    {"name": "Le Soulevé de Terre Titanesque", "hp": 95,  "atk": 24,  "defense": 11, "niveau": 4},
    {"name": "Le Coach Sadique",               "hp": 110, "atk": 25,  "defense": 12, "niveau": 4},
])
def insert_items():
    items = db[ITEM_COLLECTION]
    items.insert_many([
    # ── Armes : surtout de l'atk ──
    {"name": "Serviette Humide",           "type": "arme",   "rarity": "commun",     "atk": 3,  "defense": 0},
    {"name": "Shaker de Protéine",         "type": "arme",   "rarity": "commun",     "atk": 3,  "defense": 1},
    {"name": "Élastique de Résistance",    "type": "arme",   "rarity": "commun",     "atk": 4,  "defense": 1},
    {"name": "Corde à Sauter Fouettante",  "type": "arme",   "rarity": "rare",       "atk": 6,  "defense": 1},
    {"name": "Kettlebell de Poche",        "type": "arme",   "rarity": "rare",       "atk": 7,  "defense": 2},
    {"name": "Medecine Ball Explosif",     "type": "arme",   "rarity": "épique",     "atk": 9,  "defense": 2},
    {"name": "Barre Olympique Chromée",    "type": "arme",   "rarity": "épique",     "atk": 10, "defense": 3},
    {"name": "L'Haltère de Zeus",          "type": "arme",   "rarity": "légendaire", "atk": 14, "defense": 3},

    # ── Armures : surtout de la défense ──
    {"name": "Débardeur Troué",            "type": "armure", "rarity": "commun",     "atk": 0,  "defense": 3},
    {"name": "Legging Fluo",               "type": "armure", "rarity": "commun",     "atk": 1,  "defense": 3},
    {"name": "T-shirt Promo de la Salle",  "type": "armure", "rarity": "commun",     "atk": 0,  "defense": 4},
    {"name": "Sweat à Capuche Trempé",     "type": "armure", "rarity": "rare",       "atk": 1,  "defense": 6},
    {"name": "Ceinture de Force en Cuir",  "type": "armure", "rarity": "rare",       "atk": 2,  "defense": 7},
    {"name": "Combinaison de Compression", "type": "armure", "rarity": "épique",     "atk": 3,  "defense": 9},
    {"name": "Gilet Lesté Renforcé",       "type": "armure", "rarity": "épique",     "atk": 2,  "defense": 10},
    {"name": "L'Armure du Gainage Absolu", "type": "armure", "rarity": "légendaire", "atk": 3,  "defense": 14},
 
])
def insert_db():
    insert_characters()
    insert_monsters()
    insert_items()

def clear_db():
    db[CHARACTER_COLLECTION].delete_many({})
    db[MONSTER_COLLECTION].delete_many({})
    db[ITEM_COLLECTION].delete_many({})


clear_db()
insert_db()
