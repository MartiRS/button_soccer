from math import sqrt, pi

from worldview.VPoint import *
from worldview.WPoint import *
from worldview.WorldView import * 

import random


import keyboard
from Entitat import * 

class GameManager: 
    def __init__(self, game_state="DORMANT"): 
        #DORMANT, SELECTING, AIMING, MOVING, FORA, PENALTI
        self.game_state = game_state  #1 si estem seleccionant, 0 si no 
        self.selected = 0
        self.last_team_who_kicked = 2

    def escull_entitat(self, equip1, equip2, INPUTMANAGER):
            if self.last_team_who_kicked == 1: jugadors = equip2
            if self.last_team_who_kicked == 2: jugadors = equip1
            
            mida = len(jugadors)
            if (mida==0): self.selected = 0; self.game_state = "DORMANT"; print('Estás escollint entre un conjunt buit!')

            if (INPUTMANAGER.just_pressed("a") == True):
                jugadors[self.selected].selected = 0
                self.selected = self.selected - 1
                if self.selected == -1: self.selected = mida - 1  
                jugadors[self.selected].selected = 1

            if (INPUTMANAGER.just_pressed("d") == True): 
                jugadors[self.selected].selected = 0
                self.selected = self.selected + 1
                if self.selected == mida: self.selected = 0 
                jugadors[self.selected].selected = 1

            if (INPUTMANAGER.just_pressed("space") == True):
                self.game_state = "AIMING" #ja hem parat de seleccionar
                self.next_kicker = jugadors[self.selected]
                INPUTMANAGER.update()

    def are_we_done_moving(self, jugadors, ball=None):
        is_anyone_moving = 0
        if self.game_state == "MOVING":
            for j in jugadors:
                   if j.vx != 0 or j.vy != 0: is_anyone_moving = 1
            if ball != None: 
                if ball.vx != 0 or ball.vy != 0: is_anyone_moving = 1
            if is_anyone_moving == 0: self.game_state = "SELECTING"

    
    
    def while_moving_checks(self, jugadors1, jugadors2, ball, params):
         if self.game_state == "MOVING":
            if ball.pilota_esta_fora_lateral(params):
                self.game_state="FORA"
                for k in jugadors1+jugadors2: k.stop_moving()
                ball.stop_moving()
            if ball.pilota_surt_per_flow_corner(params):
                self.game_state="CORNER"
                for k in jugadors1+jugadors2: k.stop_moving()
                ball.stop_moving()
            self.are_we_done_moving(self, jugadors1+jugadors2, ball)

    def rutina_fora_de_joc_i_corner(self, jugadors1, jugadors2, ball, params):
        if self.game_state=="FORA" or self.game_state =="CORNER": 
            if ball.x < params["camp"]["punt_inicial"]["x"]+ params["camp"]["amplada"]/2: sig = -1
            else: sig = 1
            closer = 0; distt = 10e9
            if self.last_kicker_team == 1:
                for j in len(jugadors2): 
                    if ball.dist(j)< distt: closer = j, distt = ball.dist(j)                
            else: 
                for j in range(len(jugadors1)): 
                    if ball.dist(j)< distt: closer = j, distt = ball.dist(j)
            for k in jugadors1+jugadors2:
                if ball.dist(k) < 3*params["equips"]["radi_jugador"]: 
                    llocx = sqrt(3*params["equips"]["radi_jugador"]**2 - (ball.y-k.y)**2)
                    k.x = ball.x-sig*llocx
            if self.last_kicker_team == 1:
                closer.x = ball.x + sig*(ball.r - closer.r)
                closer.y = ball.y

                ball.x = closer -sig*(1.25 * (ball.r - closer.r))
            self.next_kicker = closer
            self.game_state = "AIMING_FROM_OUT"

    def check_falta(self, equip1, equip2, ball):
        if self.game_state=="MOVING":
            for k in equip1:
                for q in equip2:
                    if k.is_colliding(q):
                        self.game_state="FALTA"
        if self.game_state =="FALTA":
            for k in equip1+equip2: k.stop_moving()

    def rutina_de_falta(self, equip1, equip2, ball, params):
        radi_prudencial = (params["camp"]["area_gran"]["alçada"]-params["camp"]["area_petita"]["alçada"])
        ball.x = params["camp"]["punt_inicial"]["x"] + params["camp"]["amplada"]/2
        if self.last_team_who_kicked == 1:
            ball.y = params["camp"]["punt_inicial"]["y"] + params["camp"]["area_gran"]["alçada"]
        if self.last_team_who_kicked == 2:
            ball.y = params["camp"]["punt_inicial"]["y"] + params["camp"]["alçada"] - params["camp"]["area_gran"]["alçada"]
        for k in equip1 + equip2:
            if ball.dist(k) < radi_prudencial:
                if self.last_team_who_kicked == 1: 
                    k.y = ball.y + radi_prudencial
                if self.last_team_who_kicked == 2:
                    k.y = ball.y - radi_prudencial
        self.game_state = "SELECTING"

    def game_loop(self, equip1, equip2, ball, params, INPUTMANAGER, w, wv, delta_temps, DIAMETRE):
        if self.game_state=="SELECTING":
            if self.last_team_who_kicked == 2:
                self.escull_entitat(equip1, equip2, INPUTMANAGER)
            else: 
                self.enemy_throw(equip2, DIAMETRE)

        if self.game_state=="AIMING":
            self.next_kicker.pinta_fletcha(w,wv)
            self.next_kicker.apunta_i_dispara(self, delta_temps, INPUTMANAGER, DIAMETRE)
        if self.game_state=="MOVING":
            self.are_we_done_moving(equip1+equip2, ball)
        #TODO integrar corners, faltes, etc.
        #TODO integrar interaccions amb pals i tal de pilota 


    def rutina_de_dispara(self, delta_temps, INPUTMANAGER, DIAMETRE, w, wv):
        self.next_kicker.pinta_fletcha(w,wv)
        self.next_kicker.apunta_i_dispara(self, delta_temps, INPUTMANAGER, DIAMETRE)
        #en acabar el dispar, això posa el game_state a MOVING i updatea últim tirador 

    def enemy_throw(self, equip2, DIAMETRE):
        equip2[random.randint(1,len(equip2))].random_throw(self, DIAMETRE)
    




            

              
         

                   


         

            