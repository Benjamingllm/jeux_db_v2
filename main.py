

from db_interaction import get_top_scores, open_database , close_database  # noqa: I001
from game import play,leaderboard, get_valid_choice
from sys import exit
from inputs import ask_pseudo
from menu import open_inv_menu
from utils import does_user_exist, register,login


        
OPTION_MENU = [
    ("Jouer", lambda db, player : play(db, player)),
    ("Voir le classement" , leaderboard),
    ("Quitter", lambda db, player : exit()),
    ("Inventaire", lambda db, player : open_inv_menu([],None))
]   


def menu():
    db = open_database()
    player = connexion(db)
    while True :
        options = [texte for texte, fonction in OPTION_MENU]
        choice = get_valid_choice(options)
        OPTION_MENU[choice ][1](db, player)
        close_database(db)


def connexion(db):
    pseudo = ask_pseudo()
    if does_user_exist(db, pseudo):
        return login(db, pseudo)
    return register(db, pseudo)
        
    

if __name__ == "__main__" : menu()