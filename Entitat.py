from math import sqrt, pi

from worldview.VPoint import *
from worldview.WPoint import *
from worldview.WorldView import * 

from EquacioLinial import *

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
        if abs(sqrt(self.vx**2 + self.vy**2)) < diametre/50: #fet: EL *5 S'HA DE TREURE, ÉS FER PER MÉS RÀPID EL TESTING! 
            self.vx = 0
            self.vy = 0

    def pinta_seleccionat(self, w, wv):
        bottom_esq = wv.worldToView(WPoint(self.x-1.15*self.r,self.y-1.15*self.r))
        upper_dreta = wv.worldToView(WPoint(self.x+1.15*self.r,self.y+1.15*self.r))
        w.create_oval(bottom_esq.x, bottom_esq.y, upper_dreta.x, upper_dreta.y, outline = "red", fill="red") #"""width=self.r/10"""

                            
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

    def is_on_outer_border(self,params):
        RPlayer = params["equips"]["radi_jugador"]
        RBall = params["radi_pilota"]
        #NOTA: outer border el el borde vermell q suma 2*(RPlayer+RBall)
        if((self.x-self.r) < (params["camp"]["punt_inicial"]["x"]-2*(RPlayer+RBall)) or (self.x+self.r) > (params["camp"]["amplada"] + params["camp"]["punt_inicial"]["x"]+2*(RPlayer+RBall)) or
           (self.y-self.r) < (params["camp"]["punt_inicial"]["y"]-2*(RPlayer+RBall)) or (self.y+self.r) > (params["camp"]["alçada"] + params["camp"]["punt_inicial"]["y"]+2*(RPlayer+RBall))):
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

    def activate_outer_border_collision(self, params):
        RPlayer = params["equips"]["radi_jugador"]
        RBall = params["radi_pilota"]
        #NOTA: outer border el el borde vermell q suma 2*(RPlayer+RBall)
        #fem el canvi pertinent de velocitats i afegim el pushback per treure de fora i evitar bugs
        if((self.x+self.r) > (params["camp"]["amplada"] + params["camp"]["punt_inicial"]["x"]+2*(RPlayer+RBall))):
            self.vx = -self.vx
            self.x = params["camp"]["amplada"] + params["camp"]["punt_inicial"]["x"]+2*(RPlayer+RBall) - self.r
        if((self.x-self.r) < (params["camp"]["punt_inicial"]["x"]-2*(RPlayer+RBall))):
            self.vx = -self.vx
            self.x = params["camp"]["punt_inicial"]["x"] -2*(RPlayer+RBall) + self.r
        if((self.y+self.r) > (params["camp"]["alçada"] + params["camp"]["punt_inicial"]["y"]+2*(RPlayer+RBall))):
                self.vy = -self.vy
                self.y = params["camp"]["alçada"] + params["camp"]["punt_inicial"]["y"]+2*(RPlayer+RBall) - self.r
        if((self.y-self.r) < (params["camp"]["punt_inicial"]["y"]-2*(RPlayer+RBall))):
                self.vy = -self.vy
                self.y = params["camp"]["punt_inicial"]["y"]-2*(RPlayer+RBall) + self.r
                            
                
    def collision_rutine(self, other, delta_time, params):
        if self.is_colliding(other) == True: 
            self.activate_collision(other)
            #print(f'Colisió!')
    def wall_bouncing_rutine(self, delta_time, params):
        if self.is_on_border(params) == True:
            self.activate_border_collision(params)
    def outer_wall_bouncing_rutine(self, delta_time, params):
        if self.is_on_outer_border(params) == True:
            self.activate_outer_border_collision(params)
    
    
    def give_angle_from_self_to_coordinates(self, x, y):
        return EquacioLinial.angle_from_first_point_to_second_point(self.x,self.y, x,y)
    
    def give_angle_from_self_to_other(self, other):
        return self.give_angle_from_self_to_coordinates(other.x, other.y)

    def i_smell_flee_from_me(self, other, distance_to_flee):
        dist = self.dist(other)

        if dist <= distance_to_flee and distance_to_flee > (self.r + other.r):
            if dist == 0:
                angle_away = random.uniform(-math.pi, math.pi)
            else:
                angle_away = math.atan2(other.y - self.y, other.x - self.x)

            other.x = self.x + math.cos(angle_away) * distance_to_flee
            other.y = self.y + math.sin(angle_away) * distance_to_flee

    def center_the_camera_on_me(self, w, wv):
        current_camera_x = (wv.wMin.x + wv.wMax.x) / 2
        current_camera_y = (wv.wMin.y + wv.wMax.y) / 2
        wv.translateWindow(self.x - current_camera_x, self.y - current_camera_y)

        



        
                        
        
    