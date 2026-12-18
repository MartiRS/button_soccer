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


bichu = Entitat(50,50,30,80,160)
bichu2 = Entitat(200,50,30,-80,160, color="blue")

entitats_old = [bichu, bichu2]
entitats = list()
rmax = 55
mux = 0.4
for k in range(10):
    entitats.append(Player(random.uniform(ORIGIN_X_CAMP+rmax, ORIGIN_X_CAMP+WIDTH_CAMP-rmax),random.uniform(ORIGIN_Y_CAMP+rmax, ORIGIN_Y_CAMP+HEIGHT_CAMP-rmax),
                            random.uniform(10,rmax),random.uniform(mux*2*60,mux*2*160),random.uniform(mux*2*60,mux*2*240)))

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

    for element in entitats:
        element.pinta(w,wv)
        element.fregament_desacceleracio(delta_temps, params)
        element.move(delta_temps)
        #element.pinta_fletcha(w,wv)

    for ent in entitats: 
        ent.wall_bouncing_rutine(delta_temps, params)
        for other in entitats:
            if ent is not other:
                ent.collision_rutine(other, delta_temps, params)
            
    INPUTMANAGER.update()

    if GAMEMANAGER.game_state=="SELECTING":
        GAMEMANAGER.escull_entitat(entitats, INPUTMANAGER)
    if GAMEMANAGER.game_state=="AIMING":
        entitats[GAMEMANAGER.selected].pinta_fletcha(w,wv)
        entitats[GAMEMANAGER.selected].apunta_i_dispara(GAMEMANAGER, delta_temps, INPUTMANAGER, DIAMETRE)
        if GAMEMANAGER.game_state == "DORMANT" : GAMEMANAGER.game_state="SELECTING"




    w.update()
    

    time.sleep(delta_temps) #50 milisegons





