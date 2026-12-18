from Entitat import *
import math 
import tkinter as tk


class Player(Entitat):
    def __init__(self, x, y, r, vx=0, vy=0, color = "blue", mass=None, selected=0, angle_de_tir = 180, potencia = 5):
        super().__init__(x, y, r, vx, vy, color, mass)
        self.selected = selected
        self.angle_de_tir = angle_de_tir
        self.potencia = potencia

    #potencia de 1 a 10, angle de tir de 0 a 360
    def pinta_fletcha(self,w,wv):
        og = wv.worldToView(WPoint(self.x,self.y))
        multi_x = math.cos(math.radians(self.angle_de_tir))
        multi_y = math.sin(math.radians(self.angle_de_tir))
        ending = wv.worldToView(WPoint(self.x + multi_x*self.r*(1+self.potencia/10),self.y + multi_y*self.r*(1+self.potencia/10)))

        w.create_line(og.x, og.y, ending.x, ending.y, arrow=tk.LAST)