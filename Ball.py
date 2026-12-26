from Entitat import *
import math 
import tkinter as tk

class Ball(Entitat):
    def __init__(self, x, y, r, vx=0, vy=0, color = "cyan", mass=None):
        super().__init__(x, y, r, vx, vy, color, mass)

    def pilota_esta_fora_lateral(self, params):
        if((self.x-self.r) < (params["camp"]["punt_inicial"]["x"]) or 
           (self.x+self.r) > (params["camp"]["amplada"] + params["camp"]["punt_inicial"]["x"])):
            print(f'FORA DESDE BALL.PY')
            return True
        return False
        
    def pilota_surt_per_flow_corner(self,params):
        if((self.y-self.r) < (params["camp"]["punt_inicial"]["y"]) or 
           (self.y+self.r) > (params["camp"]["alçada"] + params["camp"]["punt_inicial"]["y"])):
            if((self.x) < (params["camp"]["punt_inicial"]["x"]+ params["camp"]["amplada"]/2 - params["camp"]["porteria"]["amplada"]/2) or 
            (self.x) > (params["camp"]["punt_inicial"]["x"]+ params["camp"]["amplada"]/2 + params["camp"]["porteria"]["amplada"]/2)):
                return True
        return False

    def goal_checker(self, GAMEMANAGER, params):
        if GAMEMANAGER.game_state == "MOVING":
            if (self.x+self.r < params["camp"]["punt_inicial"]["x"]+ params["camp"]["amplada"]/2 + params["camp"]["porteria"]["amplada"]/2 and
                self.x-self.r > params["camp"]["punt_inicial"]["x"]+ params["camp"]["amplada"]/2 - params["camp"]["porteria"]["amplada"]/2 and
                self.y+self.r > params["camp"]["punt_inicial"]["y"] + params["camp"]["alçada"]):
                GAMEMANAGER.team_who_just_scored = 1
                GAMEMANAGER.goals_team1 += 1
                GAMEMANAGER.set_game_state("GOAL")


            if (self.x+self.r < params["camp"]["punt_inicial"]["x"]+ params["camp"]["amplada"]/2 + params["camp"]["porteria"]["amplada"]/2 and
                self.x-self.r > params["camp"]["punt_inicial"]["x"]+ params["camp"]["amplada"]/2 - params["camp"]["porteria"]["amplada"]/2 and
                self.y-self.r < params["camp"]["punt_inicial"]["y"]):
                GAMEMANAGER.team_who_just_scored = 2
                GAMEMANAGER.goals_team2 += 1
                GAMEMANAGER.set_game_state("GOAL")



    