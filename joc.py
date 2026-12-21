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




ORIGIN_X_CAMP = params["camp"]["punt_inicial"]["x"]
ORIGIN_Y_CAMP = params["camp"]["punt_inicial"]["y"]
WIDTH_CAMP = params["camp"]["amplada"]
HEIGHT_CAMP = params["camp"]["alçada"]

AMPLADA_REAL = WIDTH_CAMP - ORIGIN_X_CAMP
ALTURA_REAL = HEIGHT_CAMP - ORIGIN_Y_CAMP

DIAMETRE = max(WIDTH_CAMP-ORIGIN_X_CAMP,HEIGHT_CAMP-ORIGIN_Y_CAMP)

ZOOM_X = params["zoom"][0]
ZOOM_Y = params["zoom"][1]

VIEW_WIDTH = 600
VIEW_HEIGHT = VIEW_WIDTH*params["zoom"][1]/params["zoom"][0]

wv = WorldView(WPoint(ORIGIN_X_CAMP,ORIGIN_Y_CAMP),WPoint(ZOOM_X,ZOOM_Y),
               VPoint(0,0),VPoint(VIEW_WIDTH, VIEW_HEIGHT))



AMPLADA_PANTALLA = 2*VIEW_WIDTH
ALÇADA_PANTALLA = 2*VIEW_HEIGHT

tkobj = tk.Tk() 
tkobj.resizable(False, False)
w = tk.Canvas(tkobj,width = VIEW_WIDTH, height = VIEW_HEIGHT) #tot ho hem de treballar en w
w.pack()

#camp = Camp(100,100,100+WIDTH_CAMP,100+HEIGHT_CAMP)
camp = Camp(ORIGIN_X_CAMP,ORIGIN_Y_CAMP,ORIGIN_X_CAMP+WIDTH_CAMP,ORIGIN_Y_CAMP+HEIGHT_CAMP)


"""entitats = list()
rmax = 55
mux = 0.4
for k in range(10):
    entitats.append(Player(random.uniform(ORIGIN_X_CAMP+rmax, ORIGIN_X_CAMP+WIDTH_CAMP-rmax),random.uniform(ORIGIN_Y_CAMP+rmax, ORIGIN_Y_CAMP+HEIGHT_CAMP-rmax),
                            random.uniform(10,rmax),random.uniform(mux*2*60,mux*2*160),random.uniform(mux*2*60,mux*2*240)))
   """ 

rplayer = params["equips"]["radi_jugador"]
EQUIP1 = [
    Player(ORIGIN_X_CAMP + WIDTH_CAMP/2, ORIGIN_Y_CAMP, rplayer, color="green"),
    Player(ORIGIN_X_CAMP + WIDTH_CAMP/2, ORIGIN_Y_CAMP + HEIGHT_CAMP/6, rplayer, color="green"),
    Player(ORIGIN_X_CAMP + WIDTH_CAMP/4, ORIGIN_Y_CAMP + HEIGHT_CAMP/6, rplayer, color="green"),
    Player(ORIGIN_X_CAMP + 3*WIDTH_CAMP/4, ORIGIN_Y_CAMP + HEIGHT_CAMP/6, rplayer, color="green"),
    Player(ORIGIN_X_CAMP + 2*WIDTH_CAMP/3, ORIGIN_Y_CAMP + HEIGHT_CAMP/3, rplayer, color="green"),
    Player(ORIGIN_X_CAMP + WIDTH_CAMP/3, ORIGIN_Y_CAMP + HEIGHT_CAMP/3, rplayer, color="green"),
]

EQUIP2 = [
    Player(ORIGIN_X_CAMP + WIDTH_CAMP/2, ORIGIN_Y_CAMP + HEIGHT_CAMP, rplayer, color="red"),
    Player(ORIGIN_X_CAMP + WIDTH_CAMP/2, ORIGIN_Y_CAMP + HEIGHT_CAMP - HEIGHT_CAMP/6, rplayer, color="red"),
    Player(ORIGIN_X_CAMP + WIDTH_CAMP/4, ORIGIN_Y_CAMP + HEIGHT_CAMP - HEIGHT_CAMP/6, rplayer, color="red"),
    Player(ORIGIN_X_CAMP + 3*WIDTH_CAMP/4, ORIGIN_Y_CAMP + HEIGHT_CAMP - HEIGHT_CAMP/6, rplayer, color="red"),
    Player(ORIGIN_X_CAMP + 2*WIDTH_CAMP/3, ORIGIN_Y_CAMP + HEIGHT_CAMP - HEIGHT_CAMP/3, rplayer, color="red"),
    Player(ORIGIN_X_CAMP + WIDTH_CAMP/3, ORIGIN_Y_CAMP + HEIGHT_CAMP - HEIGHT_CAMP/3, rplayer, color="red"),
]

ball = Ball(ORIGIN_X_CAMP + WIDTH_CAMP/2, ORIGIN_Y_CAMP + HEIGHT_CAMP/2, params["radi_pilota"], color="brown")


keys = ("w", "a", "s", "d", "space")
INPUTMANAGER = InputManager(*keys)
GAMEMANAGER = GameManager(game_state="SELECTING")

delta_temps = 1/60
chosen = 0
while True: 

    if keyboard.is_pressed("right arrow"): #per la a poses "a"
        wv.translateWindow(10,0)
    if keyboard.is_pressed("left arrow"): #per la a poses "a"
        wv.translateWindow(-10,0)
    if keyboard.is_pressed("up arrow"): #per la a poses "a"
        wv.translateWindow(0,10)
    if keyboard.is_pressed("down arrow"): #per la a poses "a"
        wv.translateWindow(0,-10)
    
    
    #pintar la pantalla 
    w.delete("all")
    camp.pinta_camp(w,wv,params) #pintar camp

    for element in EQUIP1 + EQUIP2 + [ball]:
        element.pinta(w,wv, GAMEMANAGER)
        element.fregament_desacceleracio(delta_temps, params)
        element.move(delta_temps)
        #element.pinta_fletcha(w,wv)

    for ent in EQUIP1+EQUIP2: 
        ent.wall_bouncing_rutine(delta_temps, params)
        for other in EQUIP1+EQUIP2 + [ball]:
            if ent is not other:
                ent.collision_rutine(other, delta_temps, params)
            
    INPUTMANAGER.update()


    """if GAMEMANAGER.game_state=="SELECTING":
        GAMEMANAGER.escull_entitat(EQUIP1+EQUIP2, INPUTMANAGER)
    if GAMEMANAGER.game_state=="AIMING":
        GAMEMANAGER.next_kicker.pinta_fletcha(w,wv)
        GAMEMANAGER.next_kicker.apunta_i_dispara(GAMEMANAGER, delta_temps, INPUTMANAGER, DIAMETRE)
        if GAMEMANAGER.game_state == "DORMANT" : GAMEMANAGER.game_state="SELECTING"
    if GAMEMANAGER.game_state=="MOVING":
        GAMEMANAGER.are_we_done_moving(EQUIP1+EQUIP2)

"""
    GAMEMANAGER.game_loop(EQUIP1, EQUIP2, ball, params, INPUTMANAGER, w, wv, delta_temps, DIAMETRE)

    w.update()
    

    time.sleep(delta_temps) #50 milisegons





