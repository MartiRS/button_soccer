from math import sqrt, pi

from worldview.VPoint import *
from worldview.WPoint import *
from worldview.WorldView import * 

import keyboard
from Entitat import * 

class ImputManager: 
    def __init__(self, *keys):
        self.keys = {k: False for k in keys}

    def update(self):
        for key in self.keys:
           if keyboard.is_pressed(key):
               self.keys[key] = True
           else: self.keys[key] = False 
    
    def keyDown(self, key): 
        if self.keys[key] == True: 
            print("KEY PRESIONADA")
            return True
        print("KEY NOT PRESSED")
        return False
             
