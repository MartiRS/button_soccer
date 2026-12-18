from math import sqrt, pi

from worldview.VPoint import *
from worldview.WPoint import *
from worldview.WorldView import * 

import keyboard
from Entitat import * 

class GameManager: 
    def __init__(self, game_state="DORMANT", selected=0): 
        #DORMANT, SELECTING, AIMING
        self.game_state = game_state  #1 si estem seleccionant, 0 si no 
        self.selected = selected 

    def escull_entitat(self, jugadors, INPUTMANAGER):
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
                INPUTMANAGER.update()


         

            