from Entitat import *
import math 
import tkinter as tk

class Ball(Entitat):
    def __init__(self, x, y, r, vx=0, vy=0, color = "cyan", mass=None):
        super().__init__(x, y, r, vx, vy, color, mass)

    def pilota_esta_fora_lateral(self, params):
        if((self.x-self.r) < (params["camp"]["punt_inicial"]["x"]) or 
           (self.x+self.r) > (params["camp"]["amplada"] + params["camp"]["punt_inicial"]["x"])):
            return True
        return False
        
    def pilota_surt_per_flow_corner(self,params):
        if((self.y-self.r) < (params["camp"]["punt_inicial"]["y"]) or 
           (self.y+self.r) > (params["camp"]["alçada"] + params["camp"]["punt_inicial"]["y"])):
            if((self.x) < (params["camp"]["punt_inicial"]["x"]+ params["camp"]["amplada"]/2 - params["camp"]["porteria"]["amplada"]/2) or 
            (self.x) > (params["camp"]["punt_inicial"]["x"]+ params["camp"]["amplada"]/2 + params["camp"]["porteria"]["amplada"]/2)):
                return True
        return False

    