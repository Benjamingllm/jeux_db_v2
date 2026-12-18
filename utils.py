
from blessed import Terminal
import time

from config import ITEM_COLLECTION
from db_interaction import get_player, get_specific_item, get_user_password, get_user_from_db
from models import Character, Game, Item, Monster, Player

term = Terminal()
def wait(seconds,hotkey):
    end = time.time() + seconds
    while True:
        remaining = end - time.time()
        if remaining  <= 0:
            break
        with term.cbreak():
            k = term.inkey(timeout=remaining)

        action = hotkey.get(k) or hotkey.get(k.name)
        if action:
            action()
            return          

def clear_screen():
    print("\033[H\033[2J\033[3J")


def format_names(objects):
    return [object.name for object in objects] or ["(vide)"]

def does_user_exist(db,pseudo):
    return get_user_from_db(db,pseudo) is not None



def ask_right_password(db,pseudo):
    for i in range(3):
        password = input("Entrez votre mot de passe : ")
        if right_password(db,pseudo,password):
            return True
        else:
            print("Mot de passe incorrect. Veuillez réessayer.")
    return False

def right_password(db,pseudo,password):
    right_password = get_user_password(db,pseudo)
    return password == right_password

def ask_valid_password():

    while True:
        password = input("Entrez un mot de passe : ")
        if is_valid_password(password):
            return password
        else:
            print("Mot de passe trop court. Veuillez réessayer.")


def is_valid_password(password):
    validator = [
        lambda x: len(x) >= 6
        
    ]
    return all(v(password) for v in validator)

def login(db,pseudo):
        if ask_right_password(db,pseudo):
            player = load_plauyer(db,pseudo)
            return player
        else:
            print("Nombre de tentative épuisé. Veuillez réessayer plus tard.")

def register(db,pseudo):
    password = ask_valid_password()
    player = create_player(pseudo,password,[])
    return player

def create_player(pseudo,password,inventory):
    player = Player(pseudo,password,inventory)
    return player

def load_plauyer(db,pseudo):
    player_data = get_player(db,pseudo)

    
    player = Player(player_data['pseudo'], player_data['password'])
    return player



def create_game_from_data(game_data,player,db):
    team = [Character.create_from_dict(character) for character in game_data["team"]]
    for id,char in enumerate(team) :
        char.inventory = create_items_from_id(db,game_data["inventory"])
    game = Game(player, team, game_data["score"])
    game.enemy =create_mob_from_id(db,game_data["enemy"]["_id"])
    game.inventory = create_items_from_id(db,game_data["inventory"])
    player.inventory = game.inventory
    return game

def create_items_from_id(db,item_ids):
    items = []
    for item_id in item_ids:
        item_data = get_specific_item(db,item_id)
        print(item_data)

        if item_data:
            items.append(item_data)
    return [Item.create_from_dict(item_data) for item_data in items]


def create_mob_from_id(db,mob_id):
    mob_data = get_specific_item(db,mob_id)
    if mob_data:
        return Monster.create_from_dict(mob_data)
    return None