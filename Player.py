from Entitat import *
import math 
import tkinter as tk


import random

class Player(Entitat):
    def __init__(self, x, y, r, vx=0, vy=0, color = "cyan", mass=None, selected=0, angle_de_tir = 270, potencia = 5, last_kicker=0):
        super().__init__(x, y, r, vx, vy, color, mass)
        self.selected = selected
        self.angle_de_tir = angle_de_tir
        self.potencia = potencia
        self.last_kicker=0


    def pinta(self, w, wv, GAMEMANAGER):
        super().pinta(w, wv, GAMEMANAGER)
        if self.selected == 1 and GAMEMANAGER.game_state in ["SELECTING", "AIMING"]:
            self.pinta_seleccionat(w, wv)

    #potencia de 1 a 10, angle de tir de 0 a 360
    def pinta_fletcha(self,w,wv):
        og = wv.worldToView(WPoint(self.x,self.y))
        multi_x = math.cos(math.radians(self.angle_de_tir))
        multi_y = math.sin(math.radians(self.angle_de_tir))
        neorad = self.r*(1+ 1.2*self.potencia/10)
        ending = wv.worldToView(WPoint(self.x + multi_x*neorad,self.y + multi_y*neorad))

        w.create_line(og.x, og.y, ending.x, ending.y, arrow=tk.LAST)

    def impulse(self, DIAMETER):
        multi_x = math.cos(math.radians(self.angle_de_tir))
        multi_y = math.sin(math.radians(self.angle_de_tir))
        self.vx += DIAMETER*multi_x*self.potencia/10*0.6
        self.vy += DIAMETER*multi_y*self.potencia/10*0.6
                        

    def modula_fletcha(self,GAMEMANAGER,dt, INPUTMANAGER):
        if keyboard.is_pressed("d"): 
            self.angle_de_tir = self.angle_de_tir - dt/1.5*360
        if keyboard.is_pressed("a"):
            self.angle_de_tir = self.angle_de_tir + dt/1.5*360

        if keyboard.is_pressed("w"):
            self.potencia = self.potencia + dt/1.5*10
        if keyboard.is_pressed("s"):
            self.potencia = self.potencia - dt/1.5*10

        if self.angle_de_tir<0: self.angle_de_tir += 360
        if self.angle_de_tir>360: self.angle_de_tir -= 360
        if self.potencia >10: self.potencia = 10
        if self.potencia <1: self.potencia = 1

        if INPUTMANAGER.just_pressed("space") == True:
            #print(f'a dormir!')
            GAMEMANAGER.game_state = "MOVING"
            if GAMEMANAGER.last_team_who_kicked == 2: GAMEMANAGER.last_team_who_kicked = 1
            else: GAMEMANAGER.last_team_who_kicked = 2

    def apunta_i_dispara(self,GAMEMANAGER,dt, INPUTMANAGER, DIAMETER):
        self.modula_fletcha(GAMEMANAGER,dt, INPUTMANAGER)
        if(GAMEMANAGER.game_state == "MOVING"): self.impulse(DIAMETER)


    def random_throw(self, GAMEMANAGER, DIAMETER):
        self.potencia = random.uniform(1,10)
        self.angle_de_tir = random.uniform(0,359.99)
        self.impulse(DIAMETER)
        GAMEMANAGER.game_state = "MOVING"
        if GAMEMANAGER.last_team_who_kicked == 2: GAMEMANAGER.last_team_who_kicked = 1
        else: GAMEMANAGER.last_team_who_kicked = 2
        