import tkinter as tk  #llibreria per pintar gràfics 
import time
from math import sqrt, pi
import json

import keyboard


from worldview.VPoint import *
from worldview.WPoint import *
from worldview.WorldView import * 

from Coche import * 
from Camp import *
        
class Entitat: 
    def __init__(self, x, y, r, vx=0, vy=0, color = "red"):
        self.x = x; self.y = y;
        self.r = r;
        self.vx = vx; self.vy = vy;
        self.color = color;

    def move(self, delta_time): 
        self.x = self.x + self.vx*delta_time 
        self.y = self.y + self.vy*delta_time 

    def pinta(self, w, wv):
        Pos = wv.worldToView(WPoint(self.x,self.y))
        w.create_oval(Pos.x-self.r,Pos.y-self.r,Pos.x+self.r,Pos.y+self.r, fill = self.color)

    def distancia(self, other): 
        return sqrt((self.x-other.x)^2 + (self.y-other.y)^2)
                        
    def is_colliding(self,other):
        if(self.distancia(self,other) - self.r - other.r <= 0):
            return True
        return False

    def activate_collision(self, other):
        m1 = pi * self.r^2
        m2 = pi * other.r^2
        v1x = self.vx; v1y = self.vy
        v2x = other.vx; v2y = other.vy

        self.vx = (v1x(m1-m2)+2*v2x*m2)/(m1+m2)
        self.vy = (v1y(m1-m2)+2*v2y*m2)/(m1+m2)
                
        other.vx = (v2x(m2-m1)+2*v1x*m1)/(m1+m2)
        other.vy = (v2y(m2-m1)+2*v1y*m1)/(m1+m2)

                        
                                        

        
bichu = Entitat(50,50,10,20,40)
bichu2 = Entitat(200,50,10,-20,40)

entitats = [bichu, bichu2]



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

#camp = Camp(100,100,100+WIDTH_CAMP,100+HEIGHT_CAMP)
camp = Camp(ORIGIN_X_CAMP,ORIGIN_Y_CAMP,ORIGIN_X_CAMP+WIDTH_CAMP,ORIGIN_Y_CAMP+HEIGHT_CAMP)


delta_temps = 1/60
while True: 
    #calcular los posibles movimientos   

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
        element.move(delta_temps)

    for ent in entitats: 
        for other in entitats:
            #TODO #fer comprovació de xocs 
            pass
        #https://es.wikipedia.org/wiki/Choque_el%C3%A1stico 



    w.update()

    time.sleep(delta_temps) #50 milisegons





