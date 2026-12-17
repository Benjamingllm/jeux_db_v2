from pymongo import MongoClient  # noqa: I001
from config import SCORE_COLLECTION,DB_NAME,SCORE_LIMIT
def open_database():
    client = MongoClient("mongodb://localhost:27017/")
    db = client[DB_NAME]
    return db


def close_database(db):
    db.client.close()

def get_database_items(db,collection):
    return list(db[collection].find({}, {"_id": 0}))
    





def save_score(score,pseudo,db):
    db[SCORE_COLLECTION].insert_one({
        "pseudo": pseudo,
        "score": score,
    })

def get_top_scores(db):
    filters = [
    {"$group": {"_id": "$pseudo", "score": {"$max": "$score"}}},
    {"$sort": {"score": -1}},
    {"$limit": SCORE_LIMIT},
    {"$project": {"_id": 0, "pseudo": "$_id", "score": 1}},
    ]
    return list(db["scores"].aggregate(filters))

def get_user_password(db,pseudo):
    user = db["users"].find_one({"pseudo": pseudo})
    return user["password"]

def get_user_from_db(db,pseudo):
    return db["users"].find_one({"pseudo": pseudo})


def get_player(db,pseudo):
    user = get_user_from_db(db, pseudo)
    if user:
        return {
            "pseudo": user["pseudo"],
            "password": user["password"],
            "score": user.get("score", 0),
        }
    return None

def save_player(player, db):
    db["users"].update_one(
        {"pseudo": player.name},
        {"$set": {
            "password": player.password
            
        }},
        upsert=True
    )

def save_game_state(player,game, db):
    
    game_state = {
        "player": player.name,
        "score": game.score,
        "inventory": [vars(item).copy() for item in player.inventory],
        "enemy": vars(game.enemy).copy(),
        "team": [character.to_dict() for character in game.team]

    }
    db["game_state"].insert_one(game_state)


def load_player_games(db, pseudo):
    return list(db["game_state"].find({"player": pseudo}))


def load_game_state(db, game_id):
    return db["game_state"].find_one({"_id": game_id}, {"_id": 0})
