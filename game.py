

from db_interaction import get_database_items,save_score ,save_player # noqa: I001
from display import format_character_info,display_leaderboard,clear_screen
from battle import game_loop
from models import Character, Game,Player
from config import CHARACTER_COLLECTION,MONSTER_COLLECTION,ITEM_COLLECTION
from inputs import get_valid_choice, ask_pseudo,menu_input
from config import TEAM_LENGTH
from db_interaction import get_top_scores





def play(db,player,game):
    monsters = get_database_items(db,MONSTER_COLLECTION)
    items = organized_items(db)
    game_loop(game,items,monsters,db)
    save_score(game.score,player.name,db)
    player.inventory = []
    save_player(player, db)
    menu_input()
    clear_screen()


def organized_items(db):
    raw_items = get_database_items(db,ITEM_COLLECTION)
    organized_items = {}
    for item in raw_items:
        rarity = item["rarity"]
        if rarity in organized_items:
            organized_items[rarity].append(item)
        else:
            organized_items[rarity] = [item]
    return organized_items



def create_new_game(player,characters):
    team = create_team(characters)
    game = Game(player,team,0)
    return game


def create_team(characters):
    team = []
    remaining_options = list(characters)
    while team_not_full(team):
        choice = get_valid_choice(format_character_info(remaining_options)) 
        character_infos = remaining_options[choice]
        remaining_options.pop(choice)
        character = Character.create_from_dict(character_infos)
        team.append(character)
    return team

    
def team_not_full(team):
    return len(team) < TEAM_LENGTH



def leaderboard(db):
    scores = get_top_scores(db)
    display_leaderboard(scores)
    menu_input()


 

