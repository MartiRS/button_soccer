import tkinter as tk  #llibreria per pintar gràfics 
import time
import math
import json

import keyboard

from Coche import * 

from worldview.VPoint import *
from worldview.WPoint import *
from worldview.WorldView import * 

class Campo: 
    def __init__(self,x1,y1,x2,y2):
        self.pmin = WPoint(x1,y1)
        self.pmax = WPoint(x2,y2)

    def pinta(self, w, wv):
        p1 = wv.worldToView(self.pmin)
        p2 = wv.worldToView(self.pmax)
        w.create_rectangle(p1.x,p1.y,p2.x,p2.y)
    
    def linia_central(self, w, wv):
        p1 = wv.worldToView(self.pmin)
        p2 = wv.worldToView(self.pmax)
        mid_y = (p1.y + p2.y)/2
        w.create_line(p1.x, mid_y, p2.x, mid_y)
    
    def cercle_central(self, w, wv, params):
        radi = params["camp"]["radi_centre"]
        mid_y = (self.pmin.y + self.pmax.y)/2
        mid_x = (self.pmin.x + self.pmax.x)/2
        p1 = wv.worldToView(WPoint(mid_x-radi,mid_y+radi))
        p2 = wv.worldToView(WPoint(mid_x+radi, mid_y-radi))
        w.create_oval(p1.x,p1.y,p2.x,p2.y)

    def area_gran_i_petita(self, w, wv, params):
        mid_x = (self.pmin.x + self.pmax.x)/2
        height = params["camp"]["area_gran"]["alçada"]
        width = params["camp"]["area_gran"]["amplada"]
        p1down = wv.worldToView(WPoint(mid_x-width/2,self.pmin.y))
        p2down = wv.worldToView(WPoint(mid_x+width/2, self.pmin.y+height))
        p1up = wv.worldToView(WPoint(mid_x-width/2,self.pmax.y))
        p2up = wv.worldToView(WPoint(mid_x+width/2, self.pmax.y-height))
        w.create_rectangle(p1down.x,p1down.y,p2down.x,p2down.y) #avall
        w.create_rectangle(p1up.x,p1up.y,p2up.x,p2up.y) #amunt

        height = params["camp"]["area_petita"]["alçada"]
        width = params["camp"]["area_petita"]["amplada"]
        p1down = wv.worldToView(WPoint(mid_x-width/2,self.pmin.y))
        p2down = wv.worldToView(WPoint(mid_x+width/2, self.pmin.y+height))
        p1up = wv.worldToView(WPoint(mid_x-width/2,self.pmax.y))
        p2up = wv.worldToView(WPoint(mid_x+width/2, self.pmax.y-height))
        w.create_rectangle(p1down.x,p1down.y,p2down.x,p2down.y) #avall
        w.create_rectangle(p1up.x,p1up.y,p2up.x,p2up.y) #amunt

    def porteria(self, w, wv, params):
        mid_x = (self.pmin.x + self.pmax.x)/2
        height = params["camp"]["porteria"]["alçada"]
        width = params["camp"]["porteria"]["amplada"]
        p1down = wv.worldToView(WPoint(mid_x-width/2,self.pmin.y))
        p2down = wv.worldToView(WPoint(mid_x+width/2, self.pmin.y-height))
        p1up = wv.worldToView(WPoint(mid_x-width/2,self.pmax.y))
        p2up = wv.worldToView(WPoint(mid_x+width/2, self.pmax.y+height))
        w.create_rectangle(p1down.x,p1down.y,p2down.x,p2down.y) #avall
        w.create_rectangle(p1up.x,p1up.y,p2up.x,p2up.y) #amunt
        

    def pinta_camp(self,w,wv,params):
        self.pinta(w, wv)
        self.linia_central(w, wv)
        self.cercle_central(w, wv,params)
        self.area_gran_i_petita(w, wv, params)
        self.porteria(w, wv, params)
        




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


AMPLADA_PANTALLA = 400
ALÇADA_PANTALLA = 800

tkobj = tk.Tk() 
tkobj.resizable(False, False)
w = tk.Canvas(tkobj,width = AMPLADA_PANTALLA, height = ALÇADA_PANTALLA) #tot ho hem de treballar en w
w.pack()

#campo = Campo(100,100,100+WIDTH_CAMP,100+HEIGHT_CAMP)
campo = Campo(ORIGIN_X_CAMP,ORIGIN_Y_CAMP,ORIGIN_X_CAMP+WIDTH_CAMP,ORIGIN_Y_CAMP+HEIGHT_CAMP)



c1 = Coche(50,50,30,20,3)
c2 = Coche(50,150,30,20,5)
coches = [c1,c2]
delta_temps = 0.05
while True: 
    #calcular los posibles movimientos
    for c in coches:
        c.mover()
        c.v += 0.05        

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
    campo.pinta_camp(w,wv,params) #pintar campo
    for c in coches:
        c.pinta(w)

    w.update()

    time.sleep(delta_temps) #50 milisegons





