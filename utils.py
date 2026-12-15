
from blessed import Terminal
import time

from db_interaction import get_player, get_user_password, get_user_from_db
from models import Item, Player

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
    player = create_player(0,pseudo,password,[])
    return player

def create_player(score,pseudo,password,inventory):
    player = Player(score,pseudo,password,inventory)
    return player

def load_plauyer(db,pseudo):
    player_data = get_player(db,pseudo)
    #transformer les données de l'inventaire en items si nécessaire
    inventory = []
    for item_data in player_data['inventory']:
        item = Item.create_from_dict(item_data)
        inventory.append(item)

    player = Player(player_data['score'], player_data['pseudo'], player_data['password'], inventory)
    return player