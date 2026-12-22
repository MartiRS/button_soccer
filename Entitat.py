from math import sqrt, pi

from worldview.VPoint import *
from worldview.WPoint import *
from worldview.WorldView import * 

import keyboard
import random
import math

class Entitat: 
    def __init__(self, x, y, r, vx=0, vy=0, color = "blue", mass=None):
        self.x = x; self.y = y;
        self.r = r;
        self.vx = vx; self.vy = vy;
        self.color = color;
        self.mass = pi * (self.r ** 2) if mass is None else mass
        self.x0 = x; self.y0 = y

    def move(self, delta_time): 
        self.x = self.x + self.vx*delta_time 
        self.y = self.y + self.vy*delta_time 
    
    def stop_moving(self):
        self.vx = 0; self.vy = 0

    def fregament_desacceleracio(self, delta_time, params):
        self.vx = self.vx*(1-params["camp"]["coeficient_fregament"]*delta_time)
        self.vy = self.vy*(1-params["camp"]["coeficient_fregament"]*delta_time)

        #farem una comprovació per que si l'objecte va masa lent a causa del fregament es pari directament, altrament no hi hauria mai una frenada total
        #ho farem en funció de les dimensions del camp
        diametre = max(params["camp"]["amplada"] - params["camp"]["punt_inicial"]["x"] , params["camp"]["alçada"] - params["camp"]["punt_inicial"]["y"])
        if abs(sqrt(self.vx**2 + self.vy**2)) < diametre/100*5: #TODO EL *5 S'HA DE TREURE, ÉS FER PER MÉS RÀPID EL TESTING! 
            self.vx = 0
            self.vy = 0

    def pinta_seleccionat(self, w, wv):
        bottom_esq = wv.worldToView(WPoint(self.x-self.r-3,self.y-self.r-3))
        upper_dreta = wv.worldToView(WPoint(self.x+self.r+3,self.y+self.r+3))
        w.create_oval(bottom_esq.x, bottom_esq.y, upper_dreta.x, upper_dreta.y, outline = "red", width=2)

                            
    def pinta(self, w, wv, GAMEMANAGER):
        bottom_esq = wv.worldToView(WPoint(self.x-self.r,self.y-self.r))
        upper_dreta = wv.worldToView(WPoint(self.x+self.r,self.y+self.r))
        w.create_oval(bottom_esq.x, bottom_esq.y, upper_dreta.x, upper_dreta.y, fill = self.color)

        #if (self.selected == 1 and GAMEMANAGER.game_state in ["SELECTING", "AIMING"]): self.pinta_seleccionat(w,wv)


    def distancia(self, other): 
        return sqrt((self.x-other.x)**2 + (self.y-other.y)**2)
    def dist(self,other): return self.distancia(other)
                        
    def is_colliding(self,other):
        if(self.distancia(other) - self.r - other.r < 0):
            return True
        return False

    def is_on_border(self, params):
        if((self.x-self.r) < (params["camp"]["punt_inicial"]["x"]) or (self.x+self.r) > (params["camp"]["amplada"] + params["camp"]["punt_inicial"]["x"]) or
           (self.y-self.r) < (params["camp"]["punt_inicial"]["y"]) or (self.y+self.r) > (params["camp"]["alçada"] + params["camp"]["punt_inicial"]["y"])):
            return True
        return False

    def activate_collision(self, other):
        m1 = self.mass
        m2 = other.mass
        v1x = self.vx; v1y = self.vy; v1 = sqrt(v1x**2 + v1y**2)
        v2x = other.vx; v2y = other.vy; v2 = sqrt(v2x**2 + v2y**2) 
        dist = sqrt((self.x-other.x)**2 + (self.y-other.y)**2)
        if dist == 0: return
        prod_esc1_2 = (v1x-v2x)*(self.x-other.x) + (v1y-v2y)*(self.y-other.y)
        prod_esc2_1 = prod_esc1_2

        self.vx = v1x - (2*m2/(m1+m2))*((prod_esc1_2)/(dist**2))*(self.x-other.x)
        self.vy = v1y - 2*m2/(m1+m2)*(prod_esc1_2)/(dist**2)*(self.y-other.y)
        
        other.vx = v2x - 2*m1/(m1+m2)*(prod_esc2_1)/(dist**2)*(other.x-self.x)
        other.vy = v2y - 2*m1/(m1+m2)*(prod_esc2_1)/(dist**2)*(other.y-self.y)

        #A continuació fem un "pushback" per garantir que no són una dins l'altre 
        dirx = (other.x-self.x)/dist  #direcció 1 -> 2
        diry = (other.y-self.y)/dist

        extra = self.r + other.r - dist
        
        self.x = self.x - dirx*m2/(m1+m2)*extra
        self.y = self.y - diry*m2/(m1+m2)*extra

        other.x = other.x + dirx*m1/(m1+m2)*extra
        other.y = other.y + diry*m1/(m1+m2)*extra 

    def activate_column_collision(self, column): #TODO CODI ADAPTAT AMB IA, SI DE CAS JA EL REFARÉ JO EN UN FUTUR
        #PER ARA NO SÉ SI EL FARÉ SERVIR, EL DEIXO AQUÍ QUE NO MOLESTA
        dx = self.x - column.x
        dy = self.y - column.y
        dist = sqrt(dx**2 + dy**2)
        if dist == 0:
            return

        # Normal unit vector pointing from column -> self
        nx = dx / dist
        ny = dy / dist

        # Only resolve if moving toward the column (v · n < 0)
        vn = self.vx * nx + self.vy * ny
        if vn < 0:
            # Elastic reflection against an immovable circle (m2 -> inf)
            self.vx -= 2 * vn * nx
            self.vy -= 2 * vn * ny

        # Pushback: move only self out of the column
        extra = (self.r + column.r) - dist
        if extra > 0:
            self.x += nx * extra
            self.y += ny * extra

    def activate_border_collision(self, params):
        #fem el canvi pertinent de velocitats i afegim el pushback per treure de fora i evitar bugs
        if((self.x+self.r) > (params["camp"]["amplada"] + params["camp"]["punt_inicial"]["x"])):
            self.vx = -self.vx
            self.x = params["camp"]["amplada"] + params["camp"]["punt_inicial"]["x"] - self.r
        if((self.x-self.r) < (params["camp"]["punt_inicial"]["x"])):
            self.vx = -self.vx
            self.x = params["camp"]["punt_inicial"]["x"] + self.r
        if((self.y+self.r) > (params["camp"]["alçada"] + params["camp"]["punt_inicial"]["y"])):
                self.vy = -self.vy
                self.y = params["camp"]["alçada"] + params["camp"]["punt_inicial"]["y"] - self.r
        if((self.y-self.r) < (params["camp"]["punt_inicial"]["y"])):
                self.vy = -self.vy
                self.y = params["camp"]["punt_inicial"]["y"] + self.r
                            
                
    def collision_rutine(self, other, delta_time, params):
        if self.is_colliding(other) == True: 
            self.activate_collision(other)
            #print(f'Colisió!')
    def wall_bouncing_rutine(self, delta_time, params):
        if self.is_on_border(params) == True:
            self.activate_border_collision(params)

    def give_angle_from_self_to_other(self, other):
        dx = other.x - self.x
        dy = other.y - self.y
        return math.degrees(math.atan2(dy, dx))

    def i_smell_flee_from_me(self, other, distance_to_flee):
        dist = self.dist(other)

        if dist <= distance_to_flee and distance_to_flee > (self.r + other.r):
            if dist == 0:
                angle_away = random.uniform(-math.pi, math.pi)
            else:
                angle_away = math.atan2(other.y - self.y, other.x - self.x)

            other.x = self.x + math.cos(angle_away) * distance_to_flee
            other.y = self.y + math.sin(angle_away) * distance_to_flee


        



        
                        
        
    