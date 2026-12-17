

from db_interaction import get_database_items, get_top_scores, load_player_games, open_database , close_database, save_game_state  # noqa: I001
from game import create_new_game, play,leaderboard, get_valid_choice
from sys import exit
from inputs import ask_pseudo
from menu import load_games_menu
from utils import does_user_exist, register,login


        
OPTION_MENU = [
    ("Jouer", lambda db, player : play(db, player,create_new_game(player,get_database_items(db,"characters")))),
    ("Voir le classement" , leaderboard),
    ("Quitter", lambda db, player : exit()),
    ("Charger une partie", lambda db, player : play(db, player, load_games_menu(db,player)))


]   

def menu():
    db = open_database()
    player = connexion(db)
    player.games = load_player_games(db,player.name)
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