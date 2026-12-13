from worldview.VPoint import *
from worldview.WPoint import *
from worldview.WorldView import * 

import tkinter as tk 

tkobj = tk.Tk() 
w = tk.Canvas(tkobj,width = 700, height = 700) 
w.pack()

vmin = VPoint(0,0) #la parte de arriba 
vmax = VPoint (700,700) #la esquina de abajo
#la ventana del mundo que quiero visaulizar en mi pantalla:
wmin = WPoint(0,0)
wmax = WPoint(300,100)

#quiero definir un rect. (50,50) a (200,200) 

prect1 = WPoint(50,50)
prect2 = WPoint(200,200)

wv = WorldView(wmin, wmax, vmin, vmax) #solo debes de crear el mundo una vez en la vida! 

pv1 = wv.worldToView(prect1)
pv2 = wv.worldToView(prect2)
w.create_rectangle(pv1.x,pv1.y,pv2.x,pv2.y)
w.update()

w.mainloop()