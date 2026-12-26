from Entitat import *
import math 
import tkinter as tk


import random

class Player(Entitat):
    def __init__(self, x, y, r, vx=0, vy=0, color = "cyan", mass=None, selected=0, angle_de_tir = 0, potencia = 5, last_kicker=0, team=1): #TODO 90 angle de tir
        super().__init__(x, y, r, vx, vy, color, mass)
        self.selected = selected
        self.angle_de_tir = angle_de_tir
        self.potencia = potencia
        self.last_kicker=0
        self.team = team


    def pinta(self, w, wv, GAMEMANAGER):
        is_my_turn = (self.team == 1 and GAMEMANAGER.last_team_who_kicked == 2) or (self.team == 2 and GAMEMANAGER.last_team_who_kicked == 1)
        if self.selected == 1 and GAMEMANAGER.game_state in ["SELECTING", "AIMING"] and is_my_turn:
            self.pinta_seleccionat(w, wv)
        super().pinta(w, wv, GAMEMANAGER)

    #potencia de 1 a 10, angle de tir de 0 a 360
    def pinta_fletcha(self,w,wv):
        og = wv.worldToView(WPoint(self.x,self.y))
        multi_x = math.cos(math.radians(self.angle_de_tir))
        multi_y = math.sin(math.radians(self.angle_de_tir))
        neorad = self.r*(1+ 1.6*self.potencia/10)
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
            GAMEMANAGER.set_game_state("MOVING")
            if GAMEMANAGER.last_team_who_kicked == 1: GAMEMANAGER.last_team_who_kicked = 2
            else: GAMEMANAGER.last_team_who_kicked = 1

    def apunta_i_dispara(self,GAMEMANAGER,dt, INPUTMANAGER, DIAMETER):
        self.modula_fletcha(GAMEMANAGER,dt, INPUTMANAGER)
        if(GAMEMANAGER.game_state == "MOVING"): 
            self.impulse(DIAMETER)
            self.selected = 0
            GAMEMANAGER.next_kicker = None


    def random_throw(self, GAMEMANAGER, DIAMETER):
        self.potencia = random.uniform(1,10)
        self.angle_de_tir = random.uniform(0,359.99)
        self.impulse(DIAMETER)
    
    def intelligent_throw(self, GAMEMANAGER, DIAMETER, ball, params):
        self.angle_de_tir = self.give_angle_from_self_to_other(ball)
        self.angle_de_tir += random.uniform(-30,30)
        self.potencia = random.uniform(5,10)
        try: 
            if random.uniform(0,1)<params["bot_miss_probability"]: self.angle_de_tir += 180 #le sale el tiro por la culata! 
        except: pass #cas que no tinguem bot_miss_probability al futbol.json
        self.impulse(DIAMETER)
        #TODO, podria millorar-ho molt, però vull gaudir de les vacances :(


    @staticmethod
    def create_team(team, front_row, back_row, params, team_number=1, color="green"):
        if team_number == 1: mult = 0; sig = 1
        if team_number == 2: mult = 1; sig = -1
        ORIGIN_X_CAMP = params["camp"]["punt_inicial"]["x"]
        ORIGIN_Y_CAMP = params["camp"]["punt_inicial"]["y"]
        WIDTH_CAMP = params["camp"]["amplada"]
        HEIGHT_CAMP = params["camp"]["alçada"]
        rplayer = params["equips"]["radi_jugador"]

        FRONT_ROW_INTERVAL = WIDTH_CAMP/(front_row+1)
        BACK_ROW_INTERVAL = WIDTH_CAMP/(back_row+1)
        #porter
        team.append(Player(ORIGIN_X_CAMP + WIDTH_CAMP/2, ORIGIN_Y_CAMP + sig*rplayer + mult*HEIGHT_CAMP, rplayer, color=color, team=team_number))

        #back row
        for k in range(back_row):
            team.append(Player(ORIGIN_X_CAMP + (k+1)*BACK_ROW_INTERVAL, ORIGIN_Y_CAMP + sig*HEIGHT_CAMP/6 + mult*HEIGHT_CAMP, rplayer, color=color, team=team_number))

        for k in range(front_row):
            team.append(Player(ORIGIN_X_CAMP + (k+1)*FRONT_ROW_INTERVAL, ORIGIN_Y_CAMP + sig*HEIGHT_CAMP/3 + mult*HEIGHT_CAMP, rplayer, color=color, team=team_number))


