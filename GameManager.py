from math import sqrt, pi

from worldview.VPoint import *
from worldview.WPoint import *
from worldview.WorldView import * 

import random


import keyboard
from Entitat import * 

class GameManager: 
    def __init__(self, game_state="SELECTING", meta_game_state="MENU"): 
        #DORMANT, SELECTING, AIMING, MOVING, FORA, CORNER, FALTA, GOAL
        self.game_state = game_state  #1 si estem seleccionant, 0 si no 
        self.old_game_state = self.game_state

        self.meta_game_state = meta_game_state #MENU, GAME

        self.selected = 0
        self.last_team_who_kicked = 2
        self.goals_team1 = 0
        self.goals_team2 = 0
        self.team_who_just_scored = 0
        self.ball_touched_this_kick = 0 #0 si no s'ha tocat encara, 1 si sí s'ha fet

        self.next_kicker = None

        self.buffer = 0  #si buffer >0, la màquina no farà res mentre si resta els dt fins a arribar a zero

        self.banner_text = ""
        self.banner_timer = 0

        self.camera_locked_on_ball  = False


    def set_game_state(self, game_state):
        if self.game_state == "MOVING" and self.last_team_who_kicked == 1 and game_state!="MOVING": 
            self.buffer = 2 #temps que triga la màquina a tirar
        self.old_game_state = self.game_state
        self.game_state = game_state

        if game_state in ["GOAL", "FALTA", "CORNER", "FORA"]:
            if self.game_state == "GOAL":
                self.banner_text = f"GOOOOOOL!"
            else:
                self.banner_text = f"{game_state}!"
            self.banner_timer = 1.5  #temps que el banner es queda en pantalla


    def escull_entitat(self, equip1, equip2, INPUTMANAGER):
            if self.last_team_who_kicked == 1: jugadors = equip2; print(f'ENEMIC ESCULLINT ENTITAT? HUH?')
            if self.last_team_who_kicked == 2: jugadors = equip1
            if jugadors[self.selected].selected == 0: jugadors[self.selected].selected = 1

            mida = len(jugadors)
            if (mida==0): self.selected = 0; self.set_game_state("DORMANT"); print('Estás escollint entre un conjunt buit!')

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
                self.set_game_state("AIMING") #ja hem parat de seleccionar
                self.next_kicker = jugadors[self.selected]
                INPUTMANAGER.update()

    def are_we_done_moving(self, jugadors, ball=None):
        is_anyone_moving = 0
        if self.game_state == "MOVING":
            for j in jugadors:
                   if j.vx != 0 or j.vy != 0: is_anyone_moving = 1
            if ball != None: 
                if ball.vx != 0 or ball.vy != 0: is_anyone_moving = 1
            if is_anyone_moving == 0: 
                self.set_game_state("SELECTING")

    def check_fora_i_corner(self, equip1, equip2, ball, params):
        if self.game_state == "MOVING":
            if ball.pilota_esta_fora_lateral(params):
                self.set_game_state("FORA")
                #print(f"FORA PER CULPA DE EQUIP {self.last_team_who_kicked}")
                for k in equip1+equip2: k.stop_moving()
                ball.stop_moving()
            if ball.pilota_surt_per_flow_corner(params):
                self.set_game_state("CORNER")
                #print(f"CORNER PER CULPA DE EQUIP {self.last_team_who_kicked}")
                for k in equip1+equip2: k.stop_moving()
                ball.stop_moving()
    
    
    def while_moving_checks(self, equip1, equip2, ball, params):
        self.check_fora_i_corner(equip1,equip2,ball,params)
        ball.goal_checker(self, params)
        self.check_falta(equip1, equip2, ball)
        self.are_we_done_moving(equip1+equip2, ball)


    def rutina_fora_de_joc_i_corner(self, equip1, equip2, ball, params):
        if ball.x < params["camp"]["punt_inicial"]["x"]+ params["camp"]["amplada"]/2: sig = -1 #estem esquerra
        else: sig = 1

        if ball.y - ball.r <= params["camp"]["punt_inicial"]["y"]: 
            ball.y = params["camp"]["punt_inicial"]["y"] + ball.r; 
            are_we_y_out = -1
        elif ball.y + ball.r >= params["camp"]["punt_inicial"]["y"] + params["camp"]["alçada"]:
            ball.y = params["camp"]["punt_inicial"]["y"] + params["camp"]["alçada"] - ball.r; 
            are_we_y_out = 1

        else: are_we_y_out = 0

        ball.x = params["camp"]["punt_inicial"]["x"]+ params["camp"]["amplada"]/2 + sig*(params["camp"]["amplada"]/2 - ball.r) #pilota al borde del camp com toca
                        
        radi_prudencial = 4*ball.r + 4*params["equips"]["radi_jugador"]
        closer = self.pick_chosen_and_smelly_ball(equip1, equip2, ball, radi_prudencial)
        
        #ara tenim guardat a closer el jugador de l'equip contrari més proper a la pilota, qui ara 
        #farem que es transporti al costat de la pilota per preparar-se per xutar 

        closer.x = ball.x + sig*(closer.r*1.5 + ball.r)
        closer.y = ball.y + are_we_y_out*(closer.r*1.5 + ball.r) #pel corner

        self.set_game_state("AIMING")

    def pick_chosen_and_smelly_ball(self, equip1, equip2, ball, radi_prudencial):
        closer = None
        distt = 10e9
        if self.last_team_who_kicked == 1:
            for j in equip2: 
                if ball.dist(j) < distt: closer = j; distt = ball.dist(j)              
            self.next_kicker = closer #ara els oponents tiraràn sí o sí des de fora   
        else: 
            for j in equip1: 
                if ball.dist(j)< distt: closer = j; distt = ball.dist(j)
            self.next_kicker = closer #tu també començaràs tirant per aquest 

        for k in equip1 + equip2:
            k.stop_moving()
            k.selected = 0
            ball.i_smell_flee_from_me(k,radi_prudencial)
        
        self.next_kicker.selected = 1
        return closer

    def check_falta(self, equip1, equip2, ball):
        if self.game_state == "MOVING":
            if self.ball_touched_this_kick == 0:
                for k in equip1:
                    for q in equip2:
                        if k.dist(q) <= k.r + q.r:
                            if self.game_state != "FALTA": self.set_game_state("FALTA")
                            if self.last_team_who_kicked == 1: q.i_smell_flee_from_me(k,1.05*(q.r+k.r))
                            else: k.i_smell_flee_from_me(q,1.05*(q.r+k.r)) #separació de respecte!!
                            

            if self.game_state =="FALTA":
                for k in equip1+equip2: k.stop_moving()

    def rutina_de_falta(self, equip1, equip2, ball, params):
        radi_prudencial = (params["camp"]["area_gran"]["alçada"]-params["camp"]["area_petita"]["alçada"] + ball.r + params["equips"]["radi_jugador"])
        ball.x = params["camp"]["punt_inicial"]["x"] + params["camp"]["amplada"]/2
        if self.last_team_who_kicked == 1:
            ball.y = params["camp"]["punt_inicial"]["y"] + params["camp"]["area_gran"]["alçada"]
        if self.last_team_who_kicked == 2:
            ball.y = params["camp"]["punt_inicial"]["y"] + params["camp"]["alçada"] - params["camp"]["area_gran"]["alçada"]

        #radi_prudencial = 5*ball.r + 5*params["equips"]["radi_jugador"]
        closer = self.pick_chosen_and_smelly_ball(equip1, equip2, ball, radi_prudencial)
                
                #ara tenim guardat a closer el jugador de l'equip contrari més proper a la pilota, qui ara 
                #farem que es transporti al costat de la pilota per preparar-se per xutar 
        if self.last_team_who_kicked == 1: sig = 1
        else: sig = -1
        closer.x = ball.x
        closer.y = ball.y + sig*(2*params["equips"]["radi_jugador"] + ball.r) #pel corner
        
        self.set_game_state("AIMING")        

    def game_loop(self, equip1, equip2, ball, params, INPUTMANAGER, w, wv, delta_temps, DIAMETRE, camp):

        camp.pinta_camp(w,wv,params) #pintar camp
        print(f'GameState: {self.game_state}, last thrower = {self.last_team_who_kicked}')


        for element in equip1 + equip2 + [ball]:
            element.pinta(w,wv, self)
            element.fregament_desacceleracio(delta_temps, params)
            element.move(delta_temps)


        if self.game_state=="SELECTING":
            if self.last_team_who_kicked == 2:
                self.escull_entitat(equip1, equip2, INPUTMANAGER)
            else: 
                self.set_game_state("AIMING")

        if self.game_state=="AIMING":
            if self.ball_touched_this_kick == 1: self.ball_touched_this_kick = 0
            if self.last_team_who_kicked == 1: 
                self.enemy_throw(equip2, DIAMETRE, delta_temps, ball, params)
            else: 
                self.rutina_de_dispara(delta_temps, INPUTMANAGER, DIAMETRE, w, wv)

        for ent in equip1+equip2: 
                ent.outer_wall_bouncing_rutine(delta_temps, params)
                for other in equip1+equip2:
                    if ent is not other:
                        ent.collision_rutine(other, delta_temps, params)
        for ent in equip1 + equip2:
            if ball.is_colliding(ent) == True: 
                ball.activate_collision(ent)
                if self.game_state=="MOVING":
                    self.ball_touched_this_kick = 1 

        if self.game_state=="MOVING":
            self.while_moving_checks(equip1, equip2, ball, params)            

        if self.game_state =="FORA" or self.game_state == "CORNER":
            self.rutina_fora_de_joc_i_corner(equip1, equip2, ball, params)

        if self.game_state=="FALTA": 
            self.rutina_de_falta(equip1, equip2, ball, params)

        if self.game_state=="GOAL":
            self.rutina_de_gol(equip1, equip2, ball)

        self.pinta_hud(w, delta_temps, params)  

        self.toggle_camera_lock_on_ball(INPUTMANAGER)
        if self.camera_locked_on_ball == True:
            ball.center_the_camera_on_me(w,wv)
        else:
            velocitat_transllat= DIAMETRE/200
            if keyboard.is_pressed("right arrow"): #per la a poses "a"
                wv.translateWindow(velocitat_transllat,0)
            if keyboard.is_pressed("left arrow"): #per la a poses "a"
                wv.translateWindow(-velocitat_transllat,0)
            if keyboard.is_pressed("up arrow"): #per la a poses "a"
                wv.translateWindow(0,velocitat_transllat)
            if keyboard.is_pressed("down arrow"): #per la a poses "a"
                wv.translateWindow(0,-velocitat_transllat)

            

    def rutina_de_gol(self, equip1, equip2, ball):
            #print(f"executant goal state thingie")
            self.set_game_state("SELECTING")
            for k in equip1 + equip2 + [ball]:
                k.x = k.x0; k.y = k.y0; k.vx = 0; k.vy = 0
            if self.team_who_just_scored == 1: self.last_team_who_kicked = 1
            if self.team_who_just_scored == 2: self.last_team_who_kicked = 2

    def rutina_de_dispara(self, delta_temps, INPUTMANAGER, DIAMETRE, w, wv):
        self.next_kicker.pinta_fletcha(w,wv)
        self.next_kicker.apunta_i_dispara(self, delta_temps, INPUTMANAGER, DIAMETRE)
        #en acabar el dispar, això posa el game_state a MOVING i el self.last_team_who_kicked . A més, fa next_kicker a none

    def enemy_throw(self, equip2, DIAMETRE, delta_temps, ball, params):
        if self.buffer > 0:
            if self.next_kicker == None:  
                if self.buffer%0.25 < delta_temps:    
                    for k in equip2: k.selected = 0
                    equip2[random.randint(1,len(equip2)-1)].selected = 1
            else: 
                self.next_kicker.selected = 1
            self.buffer -= delta_temps
            if self.buffer <= 0: 
                self.buffer = 0
                for k in equip2: k.selected = 0
        else:
            self.ball_touched_this_kick = 0
            if self.next_kicker != None: 
                self.next_kicker.intelligent_throw(self, DIAMETRE, ball, params)
                self.next_kicker = None
            else:
                equip2[random.randint(1,len(equip2)-1)].intelligent_throw(self, DIAMETRE, ball, params)
            self.last_team_who_kicked = 2
            self.set_game_state("MOVING")
        
    def pinta_hud(self, w, delta_temps, params):
        #IMPORTANT: Atés que no conec la sintaxi del que envolta el fer el hud i no veig gaire benefici
        # en invertir temps aquí (és nadal!), he fet aquesta rutina amb IA (Gemini)
        # Read real canvas size (fallback to params if window hasn't rendered frame 1 yet)
        cw = w.winfo_width()
        ch = w.winfo_height()
        if cw <= 1 or ch <= 1:
            cw = 600
            ch = int(600 * params["zoom"][1] / params["zoom"][0])

        # Base scale reference on the smaller dimension so text never overflows narrow or short windows
        min_dim = min(cw, ch)

        # --- 1. SCOREBOARD (Top-Center) ---
        score_font_size = max(10, int(min_dim * 0.025))
        sb_half_w = min(cw * 0.45, score_font_size * 12)
        sb_top = ch * 0.015
        sb_bottom = sb_top + score_font_size * 2.2
        sb_center_y = (sb_top + sb_bottom) / 2

        score_text = f"HUMÀ: {self.goals_team1}   -   {self.goals_team2} :BOT"

        w.create_rectangle(
            cw / 2 - sb_half_w, sb_top,
            cw / 2 + sb_half_w, sb_bottom,
            fill="black", outline="white", width=max(1, int(min_dim * 0.003))
        )
        w.create_text(
            cw / 2, sb_center_y,
            text=score_text,
            fill="white",
            font=("Arial", score_font_size, "bold")
        )

        # --- 2. EVENT BANNER (Screen Center) ---
        if self.banner_timer > 0:
            self.banner_timer -= delta_temps

            banner_font_size = max(14, int(min_dim * 0.05))
            bn_half_w = min(cw * 0.45, banner_font_size * 6)
            bn_half_h = banner_font_size * 1.3

            w.create_rectangle(
                cw / 2 - bn_half_w, ch / 2 - bn_half_h,
                cw / 2 + bn_half_w, ch / 2 + bn_half_h,
                fill="#111111", outline="yellow", width=max(2, int(min_dim * 0.005))
            )
            w.create_text(
                cw / 2, ch / 2,
                text=self.banner_text,
                fill="yellow",
                font=("Arial", banner_font_size, "bold")
            )

            if self.banner_timer <= 0:
                self.banner_text = ""
        """# --- 3. CONTROLS BAR (Bottom-Center) ---
        ctrl_font_size = max(14, int(min_dim * 0.02))
        line_h = ctrl_font_size * 1.35
        ctrl_lines = [
            "Controls: WASD per moviments i ESPAI per escollir o disparar",
            "Prem R per activar/desactivar camera-lock a la pilota.",
            "En cas que estigui desactivat, pots moure-la amb les fletxes"
        ]
        ctrl_h = line_h * len(ctrl_lines) + ctrl_font_size * 0.8
        ctrl_bottom = ch - ch * 0.015
        ctrl_top = ctrl_bottom - ctrl_h
        ctrl_half_w = min(cw * 0.48, max(len(line) for line in ctrl_lines) * ctrl_font_size * 0.36)

        w.create_rectangle(
            cw / 2 - ctrl_half_w, ctrl_top,
            cw / 2 + ctrl_half_w, ctrl_bottom,
            fill="black", outline="white", width=max(1, int(min_dim * 0.0025))
        )
        for i, line in enumerate(ctrl_lines):
            y = ctrl_top + ctrl_font_size * 0.4 + (i + 0.5) * line_h
            w.create_text(
                cw / 2, y,
                text=line,
                fill="white",
                font=("Arial", ctrl_font_size)
            )"""


    def toggle_camera_lock_on_ball(self, INPUTMANAGER):
        if INPUTMANAGER.just_pressed("r") == True:
            self.camera_locked_on_ball = not self.camera_locked_on_ball

    def pinta_portada(self, w, wv, params):
        cw = w.winfo_width()
        ch = w.winfo_height()

        w.create_rectangle(0, 0, cw, ch, fill="#000000", outline="", width=0)


        cw = w.winfo_width()
        ch = w.winfo_height()
        min_dim = min(cw, ch)

        title_font_size = max(14, int(min_dim * 0.05))
        subtitle_font_size = int(title_font_size*0.67)

        w.create_text(
            cw / 2, ch / 2- ch*0.07,
            text="BUTTON SOCCER",
            fill="#FFFFFF",
            font=("Arial", title_font_size, "bold")
        )
        w.create_text(
            cw / 2, ch / 2+ ch*0.07,
            text="ESPAI per començar",
            fill="#FFFFFF",
            font=("Arial", subtitle_font_size, "bold")
        )

        # --- 3. CONTROLS BAR (Bottom-Center) ---
        ctrl_font_size = max(14, int(min_dim * 0.02))
        line_h = ctrl_font_size * 1.35
        ctrl_lines = [
            "Controls: WASD per moviments i ESPAI per escollir o disparar",
            "Prem R per activar/desactivar camera-lock a la pilota.",
            "En cas que estigui desactivat, pots moure-la amb les fletxes"
        ]
        ctrl_h = line_h * len(ctrl_lines) + ctrl_font_size * 0.8
        ctrl_bottom = ch - ch * 0.015
        ctrl_top = ctrl_bottom - ctrl_h
        ctrl_half_w = min(cw * 0.48, max(len(line) for line in ctrl_lines) * ctrl_font_size * 0.36)
        
        for i, line in enumerate(ctrl_lines):
            y = ctrl_top + ctrl_font_size * 0.4 + (i + 0.5) * line_h
            w.create_text(
                cw / 2, y,
                text=line,
                fill="white",
                font=("Arial", ctrl_font_size)
            )


            

              
         

                   


         

            