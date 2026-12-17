

from db_interaction import get_database_items, save_game_state
from display import  display_fight_info# noqa: I001
from inputs import get_valid_choice
from utils import wait
from models import  Monster, Attack, Dead,Drop,Item
import random
from config import ROUND_TIME_GAP
from menu import open_inv_menu


def game_loop(game,items,monsters,db):
    team = game.team
    player = game.player
    score = game.score
    GAME_MENU_OPTIONS = [
        ("Inventaire", lambda: open_inv_menu(team, player)),
        ("Continuer", lambda: None),
        ("Sauvegarder", lambda: save_game_state(player, game, db)),
    ]
    alive_monsters = []
    options = [texte for texte, _ in GAME_MENU_OPTIONS]
    hotkeys = {"m": lambda: GAME_MENU_OPTIONS[get_valid_choice(options)][1]() }
    while is_team_alive(team):
        alive_monsters.append(pick_new_monster(monsters))
        game.enemy = get_monster_choice(alive_monsters)

        while not game.enemy.is_dead() and is_team_alive(team) :
           
            events = monster_attack(team,game.enemy)
            events += team_attack(team,game.enemy,items,player)
            game.score+=1
            display_fight_info(alive_team(team),game.enemy,events,is_team_alive(team),game.score)
            wait(ROUND_TIME_GAP,hotkeys)
            if can_monster_spawn(alive_monsters,game.score):
                alive_monsters.append(pick_new_monster(monsters))
                game.enemy = get_monster_choice(alive_monsters)
        alive_monsters.remove(game.enemy)


def get_monster_choice(alive_monsters):
    names = [monster.name for monster in alive_monsters]
    choice = get_valid_choice(names)
    return alive_monsters[choice]


def can_monster_spawn(alive,score):
    if score%3 == 0:
        return True
    if len(alive) > 3:
        return True
    return False

def monster_attack(team,monster):
    events = []
    if monster.is_dead():
        return []
    
    character = pick_alive_character(team)
    damages = character.take_damage(monster.atk)
    
    if character.is_dead():
        event = Dead(character,monster)
        events.append(event)
        return events

    event = Attack(character,monster,damages)
    events.append(event)
    return events




def pick_alive_character(team):
    return random.choice(alive_team(team))

    

def team_attack(team,monster,items,player):

    events = []
    
    for character in alive_team(team) :
        damages = monster.take_damage(character.atk)
        if monster.is_dead():
            events.append(Dead(monster,character))
            events.append(Drop(character,monster,drop_item(monster,player,items)))
            return events
        event = Attack(monster,character,damages)
        events.append(event)    
    return events

def drop_item(monster,player,items):
    rarity_dict = monster.rarity_dict
    item = pick_random_item(rarity_dict,items)
    item_instance = Item(**item)
    player.add_item(item_instance)
    return item_instance




def pick_random_item(rarity_dict,items):
    rarity = pick_rarity(rarity_dict)
    item = pick_item(rarity,items)
    return item

def pick_item(rarity,items):
    item_list = items[rarity]
    return random.choice(item_list)

def pick_rarity(rarity_dict):
    rarity_list = list(rarity_dict.keys())
    wheight = rarity_dict.values()
    return random.choices(rarity_list,weights= wheight)[0]



def alive_team(team):
    return [character for character in team if not character.is_dead()]

def is_team_alive(team):
    return len(alive_team(team)) > 0

def pick_new_monster(monsters):
    random_monster = random.choice(monsters)
    monster_instance = Monster.create_from_dict(random_monster)
    return monster_instance
    

