import keyboard

class InputManager: 
    def __init__(self, *keys):
        self.keys = {k: False for k in keys}
        self.prev_keys = {k: False for k in keys}

    def update(self):
        self.prev_keys = self.keys.copy()
        for key in self.keys:
            self.keys[key] = bool(keyboard.is_pressed(key))
    
    def keyDown(self, key):
        return self.keys.get(key, False)

    def just_pressed(self, key):
        #return self.keys.get(key, False) and not self.prev_keys.get(key, False)
        if (self.keys.get(key, False) == True and self.prev_keys.get(key, False) == False):
            return True
        return False
             
