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

VIEW_WIDTH = params["zoom"][0]
VIEW_HEIGHT = params["zoom"][1]

wv = WorldView(WPoint(ORIGIN_X_CAMP,ORIGIN_Y_CAMP),WPoint(WIDTH_CAMP,HEIGHT_CAMP),
               VPoint(0,0),VPoint(VIEW_WIDTH, VIEW_HEIGHT))

HALF_WORLD_X = (WIDTH_CAMP + ORIGIN_X_CAMP)/2
HALF_WORLD_Y = (HEIGHT_CAMP + ORIGIN_Y_CAMP)/2


AMPLADA_PANTALLA = VIEW_WIDTH*1.25#400
ALÇADA_PANTALLA = VIEW_HEIGHT*1.25#800

tkobj = tk.Tk() 
tkobj.resizable(False, False)
w = tk.Canvas(tkobj,width = AMPLADA_PANTALLA, height = ALÇADA_PANTALLA) #tot ho hem de treballar en w
w.pack()

#camp = Camp(100,100,100+WIDTH_CAMP,100+HEIGHT_CAMP)
camp = Camp(ORIGIN_X_CAMP,ORIGIN_Y_CAMP,ORIGIN_X_CAMP+WIDTH_CAMP,ORIGIN_Y_CAMP+HEIGHT_CAMP)


bichu = Entitat(50,50,30,80,160)
bichu2 = Entitat(200,50,30,-80,160, color="blue")

entitats_old = [bichu, bichu2]
entitats = list()
rmax = 55
for k in range(10):
    entitats.append(Player(random.uniform(ORIGIN_X_CAMP+rmax, ORIGIN_X_CAMP+WIDTH_CAMP-rmax),random.uniform(ORIGIN_Y_CAMP+rmax, ORIGIN_Y_CAMP+HEIGHT_CAMP-rmax),
                            random.uniform(10,rmax),random.uniform(2*60,2*160),random.uniform(2*60,2*240)))

keys = ("w", "a", "s", "d", "space")
INPUTMANAGER = InputManager(*keys)
GAMEMANAGER = GameManager(0)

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
        element.pinta_fletcha(w,wv)

    for ent in entitats: 
        ent.wall_bouncing_rutine(delta_temps, params)
        for other in entitats:
            if ent is not other:
                ent.collision_rutine(other, delta_temps, params)
            
    INPUTMANAGER.update()
    GAMEMANAGER.escull_entitat(entitats, INPUTMANAGER)

    if GAMEMANAGER.selecting_state==1:
        GAMEMANAGER.escull_entitat(entitats, INPUTMANAGER)
    else: pass




    w.update()
    

    time.sleep(delta_temps) #50 milisegons





