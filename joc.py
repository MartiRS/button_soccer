import tkinter as tk  #llibreria per pintar gràfics 
import time
from math import sqrt, pi
import json
import random
import keyboard


from worldview.VPoint import *
from worldview.WPoint import *
from worldview.WorldView import * 

from Camp import *
from Entitat import *
from GameManager import *
from InputManager import *
from Player import *
from Ball import *



f = open("futbol.json","r", encoding="utf-8")
params = json.load(f) #el resultat es guarda en un diccionari

params["bot_miss_probability"] = 0.1 #probabilitat d'error parametritzable!
delta_temps = 1/60
VIEW_WIDTH = 600
VIEW_HEIGHT = VIEW_WIDTH*params["zoom"][1]/params["zoom"][0]


ORIGIN_X_CAMP = params["camp"]["punt_inicial"]["x"]
ORIGIN_Y_CAMP = params["camp"]["punt_inicial"]["y"]
WIDTH_CAMP = params["camp"]["amplada"]
HEIGHT_CAMP = params["camp"]["alçada"]

AMPLADA_REAL = WIDTH_CAMP - ORIGIN_X_CAMP
ALTURA_REAL = HEIGHT_CAMP - ORIGIN_Y_CAMP

DIAMETRE = max(WIDTH_CAMP-ORIGIN_X_CAMP,HEIGHT_CAMP-ORIGIN_Y_CAMP)

ZOOM_X = params["zoom"][0]
ZOOM_Y = params["zoom"][1]

wv = WorldView(WPoint(ORIGIN_X_CAMP,ORIGIN_Y_CAMP),WPoint(ZOOM_X,ZOOM_Y),
               VPoint(0,0),VPoint(VIEW_WIDTH, VIEW_HEIGHT))

#centrem la pestanya al centre del camp a l'inici
camp_center_x = ORIGIN_X_CAMP + WIDTH_CAMP / 2
camp_center_y = ORIGIN_Y_CAMP + HEIGHT_CAMP / 2
view_center_x = (ZOOM_X + ORIGIN_X_CAMP) / 2
view_center_y = (ZOOM_Y + ORIGIN_Y_CAMP) / 2
wv.translateWindow(camp_center_x - view_center_x, camp_center_y - view_center_y)

AMPLADA_PANTALLA = 2*VIEW_WIDTH
ALÇADA_PANTALLA = 2*VIEW_HEIGHT

tkobj = tk.Tk() 
tkobj.resizable(False, False)
w = tk.Canvas(tkobj,width = VIEW_WIDTH, height = VIEW_HEIGHT) #tot ho hem de treballar en w
w.pack()

#camp = Camp(100,100,100+WIDTH_CAMP,100+HEIGHT_CAMP)
camp = Camp(ORIGIN_X_CAMP,ORIGIN_Y_CAMP,ORIGIN_X_CAMP+WIDTH_CAMP,ORIGIN_Y_CAMP+HEIGHT_CAMP)


NUM_JUGADORS = params["equips"]["num_jugadors"]
front_row = (NUM_JUGADORS - 1) // 2 #DIVISIÓ ENTERA! 
back_row = (NUM_JUGADORS - 1) // 2 + (NUM_JUGADORS - 1)%2
JOGADORS_A_PORTERIA = 1
rplayer = params["equips"]["radi_jugador"]


EQUIP1 = list()
EQUIP2 = list()
Player.create_team(EQUIP1,front_row,back_row,params,1,"green")
Player.create_team(EQUIP2,front_row,back_row,params,2,"orange")
#EQUIP1.append(Player(ORIGIN_X_CAMP + WIDTH_CAMP/3, ORIGIN_Y_CAMP + HEIGHT_CAMP/2, rplayer, color="green"))
ball = Ball(ORIGIN_X_CAMP + WIDTH_CAMP/2, ORIGIN_Y_CAMP + HEIGHT_CAMP/2, params["radi_pilota"], color="brown")


keys = ("w", "a", "s", "d", "space", "r")
INPUTMANAGER = InputManager(*keys)
GAMEMANAGER = GameManager()


chosen = 0
velocitat_transllat= DIAMETRE/200
while True: 
    INPUTMANAGER.update()
    w.delete("all")
    """if keyboard.is_pressed("h"): #per la a poses "a"
        ball.x += -6
    if keyboard.is_pressed("k"): #per la a poses "a"
        ball.x += 6
    if keyboard.is_pressed("u"): #per la a poses "a"
        ball.y += 6
    if keyboard.is_pressed("j"): #per la a poses "a"
        ball.y += -6  """
    
    if GAMEMANAGER.meta_game_state == "MENU":
        GAMEMANAGER.pinta_portada(w,wv,params)
        if keyboard.is_pressed("space"):
            GAMEMANAGER.meta_game_state = "GAME"
    elif GAMEMANAGER.meta_game_state == "GAME":
        GAMEMANAGER.game_loop(EQUIP1, EQUIP2, ball, params, INPUTMANAGER, w, wv, delta_temps, DIAMETRE, camp)
         

    #pintar la pantalla 

    w.update()
    

    time.sleep(delta_temps) #50 milisegons





