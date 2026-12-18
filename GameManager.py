from math import sqrt, pi

from worldview.VPoint import *
from worldview.WPoint import *
from worldview.WorldView import * 

import keyboard
from Entitat import * 

class GameManager: 
    def __init__(self, selected, selecting_state=0): 
        self.selecting_state = selecting_state  #1 si estem seleccionant, 0 si no 
        self.selected = selected 

    def escull_entitat(self, jugadors, IMPUTMANAGER):
            mida = len(jugadors)
            if (mida==0): self.selected = 0; self.selecting_state = 1; print('Estás escollint entre un conjunt buit!')

            if (IMPUTMANAGER.just_pressed("a") == True):
                jugadors[self.selected].selected = 0
                self.selected = self.selected - 1
                if self.selected == -1: self.selected = mida - 1  
                jugadors[self.selected].selected = 1

            if (IMPUTMANAGER.just_pressed("d") == True): 
                jugadors[self.selected].selected = 0
                self.selected = self.selected + 1
                if self.selected == mida: self.selected = 0 
                jugadors[self.selected].selected = 1

            if (IMPUTMANAGER.just_pressed("space") == True):
                self.selecting_state = 0 #ja hem parat de seleccionar

            