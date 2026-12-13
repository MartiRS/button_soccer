class Coche: 
    def __init__(self,x,y,w,h,v):
        self.x,self.y,self.w,self.h,self.v = x,y,w,h,v
    def pinta(self, w):
        w.create_rectangle(self.x,self.y,self.x+self.w, self.y+self.h) 
    def mover(self):
        self.x += self.v
    def acelerar(self, increment):
        self.v += increment