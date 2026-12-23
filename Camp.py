from worldview.VPoint import *
from worldview.WPoint import *
from worldview.WorldView import * 

class Camp: 
    def __init__(self,x1,y1,x2,y2):
        self.pmin = WPoint(x1,y1)
        self.pmax = WPoint(x2,y2)

    def pinta(self, w, wv):
        p1 = wv.worldToView(self.pmin)
        p2 = wv.worldToView(self.pmax)
        w.create_rectangle(p1.x,p1.y,p2.x,p2.y,fill="#B6FF62",)

    def pinta_bouncy_border(self,w,wv,params):
        RPlayer = params["equips"]["radi_jugador"]
        RBall = params["radi_pilota"]
        pmin= WPoint(self.pmin.x-2*(RPlayer+RBall),self.pmin.y-2*(RPlayer+RBall))
        pmax= WPoint(self.pmax.x+2*(RPlayer+RBall),self.pmax.y+2*(RPlayer+RBall))
        p1 = wv.worldToView(pmin)
        p2 = wv.worldToView(pmax)
        w.create_rectangle(p1.x,p1.y,p2.x,p2.y,outline="red",fill="#96FF1E")

    
    def linia_central(self, w, wv):
        p1 = wv.worldToView(self.pmin)
        p2 = wv.worldToView(self.pmax)
        mid_y = (p1.y + p2.y)/2
        w.create_line(p1.x, mid_y, p2.x, mid_y)
    
    def cercle_central(self, w, wv, params):
        radi = params["camp"]["radi_centre"]
        mid_y = (self.pmin.y + self.pmax.y)/2
        mid_x = (self.pmin.x + self.pmax.x)/2
        p1 = wv.worldToView(WPoint(mid_x-radi,mid_y+radi))
        p2 = wv.worldToView(WPoint(mid_x+radi, mid_y-radi))
        w.create_oval(p1.x,p1.y,p2.x,p2.y)

    def area_gran_i_petita(self, w, wv, params):
        mid_x = (self.pmin.x + self.pmax.x)/2
        height = params["camp"]["area_gran"]["alçada"]
        width = params["camp"]["area_gran"]["amplada"]
        p1down = wv.worldToView(WPoint(mid_x-width/2,self.pmin.y))
        p2down = wv.worldToView(WPoint(mid_x+width/2, self.pmin.y+height))
        p1up = wv.worldToView(WPoint(mid_x-width/2,self.pmax.y))
        p2up = wv.worldToView(WPoint(mid_x+width/2, self.pmax.y-height))
        w.create_rectangle(p1down.x,p1down.y,p2down.x,p2down.y) #avall
        w.create_rectangle(p1up.x,p1up.y,p2up.x,p2up.y) #amunt

        height = params["camp"]["area_petita"]["alçada"]
        width = params["camp"]["area_petita"]["amplada"]
        p1down = wv.worldToView(WPoint(mid_x-width/2,self.pmin.y))
        p2down = wv.worldToView(WPoint(mid_x+width/2, self.pmin.y+height))
        p1up = wv.worldToView(WPoint(mid_x-width/2,self.pmax.y))
        p2up = wv.worldToView(WPoint(mid_x+width/2, self.pmax.y-height))
        w.create_rectangle(p1down.x,p1down.y,p2down.x,p2down.y) #avall
        w.create_rectangle(p1up.x,p1up.y,p2up.x,p2up.y) #amunt

    def porteria(self, w, wv, params):
        mid_x = (self.pmin.x + self.pmax.x)/2
        height = params["camp"]["porteria"]["alçada"]
        width = params["camp"]["porteria"]["amplada"]
        p1down = wv.worldToView(WPoint(mid_x-width/2,self.pmin.y))
        p2down = wv.worldToView(WPoint(mid_x+width/2, self.pmin.y-height))
        p1up = wv.worldToView(WPoint(mid_x-width/2,self.pmax.y))
        p2up = wv.worldToView(WPoint(mid_x+width/2, self.pmax.y+height))
        w.create_rectangle(p1down.x,p1down.y,p2down.x,p2down.y,fill="#E4FFC5") #avall
        w.create_rectangle(p1up.x,p1up.y,p2up.x,p2up.y,fill="#E4FFC5") #amunt
        

    def pinta_camp(self,w,wv,params):
        self.pinta_bouncy_border(w, wv, params)
        self.pinta(w, wv)
        self.linia_central(w, wv)
        self.cercle_central(w, wv,params)
        self.area_gran_i_petita(w, wv, params)
        self.porteria(w, wv, params)
