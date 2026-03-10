"""
Numerical Methods Calculator
Group 1: Jay Han Louie's Villaflor, Queenie Kaye Villaflor, Sonnygreg Del Parto
Pixel-art OS/Game theme — Tkinter
"""

import tkinter as tk
from tkinter import ttk
import math, re

# ══════════════════════════════════════════════════════════════════
#  COLOUR PALETTE
# ══════════════════════════════════════════════════════════════════
C = {
    "sky":        "#7ec8e3",
    "sky_dark":   "#5aaec7",
    "grass":      "#4a7c59",
    "grass_lt":   "#6aab78",
    "bg_os":      "#5b7fa6",
    "bg_win":     "#c8d8e8",
    "bg_dark":    "#1a2744",
    "bg_mid":     "#1e2f52",
    "bg_card":    "#162040",
    "win_title":  "#000080",
    "win_body":   "#d4d0c8",
    "teal":       "#00c8c8",
    "teal_dark":  "#009090",
    "gold":       "#f0c040",
    "gold_dark":  "#c89020",
    "green_btn":  "#40a840",
    "green_dark": "#208020",
    "green_px":   "#52e052",
    "red_px":     "#e83030",
    "orange":     "#e8803a",
    "sand":       "#f0d080",
    "purple":     "#8050c0",
    "text":       "#f0f0e8",
    "text_dark":  "#202020",
    "muted":      "#90b0d0",
    "white":      "#ffffff",
    "black":      "#000000",
    "output_bg":  "#081020",
    "output_fg":  "#80ffcc",
    "btn_num":    "#1d3557",
    "btn_op":     "#2060a0",
    "btn_eq":     "#e0c030",
    "btn_clr":    "#c02020",
    "arrow":      "#d4a853",
}

def pf(size, bold=False):
    return ("Courier", size, "bold" if bold else "normal")

# ══════════════════════════════════════════════════════════════════
#  EXPRESSION EVALUATOR
# ══════════════════════════════════════════════════════════════════
def eval_expr(raw, x):
    e = str(raw).strip()
    e = e.replace("−","-").replace("×","*").replace("÷","/")
    e = e.lower().replace(" ","")
    e = re.sub(r'\bpi\b', str(math.pi), e)
    e = re.sub(r'\be\b(?![a-z(])', str(math.e), e)
    for fn in ['sinh','cosh','tanh','asin','acos','atan','sin','cos','tan','exp','log','sqrt','abs']:
        e = re.sub(r'\b'+fn+r'\b', 'math.'+fn, e)
    e = re.sub(r'(\d)(x)', r'\1*\2', e)
    e = re.sub(r'(\d)\(', r'\1*(', e)
    e = re.sub(r'\)\(', r')*(', e)
    e = re.sub(r'\)(x)', r')*\1', e)
    e = e.replace('x', f'({x})')
    e = e.replace('^','**')
    try:
        result = eval(e, {"__builtins__":{}, "math":math})
        if not isinstance(result,(int,float)) or math.isnan(result):
            raise ValueError()
        return float(result)
    except:
        raise ValueError(f'Bad expr: "{raw}" — use * for multiply, ^ for power')

# ══════════════════════════════════════════════════════════════════
#  UI HELPERS
# ══════════════════════════════════════════════════════════════════
def px_frame(parent, color=None, bg=None, bd=3, **kw):
    color = color or C["teal"]
    bg    = bg    or C["bg_mid"]
    f = tk.Frame(parent, bg=color, padx=bd, pady=bd, **kw)
    inner = tk.Frame(f, bg=bg)
    inner.pack(fill="both", expand=True)
    return f, inner

def win_frame(parent, title, title_bg=None, body_bg=None):
    title_bg = title_bg or C["win_title"]
    body_bg  = body_bg  or C["bg_dark"]
    outer = tk.Frame(parent, bg=C["black"], padx=2, pady=2)
    tbar = tk.Frame(outer, bg=title_bg, height=22)
    tbar.pack(fill="x"); tbar.pack_propagate(False)
    tk.Label(tbar, text=f" {title}", bg=title_bg, fg=C["white"],
             font=("Courier",9,"bold"), anchor="w").pack(side="left", fill="y", padx=4)
    for sym, col in [("_","#a0a0a0"),("□","#a0a0a0"),("✕","#e84040")]:
        tk.Label(tbar, text=sym, bg=col, fg=C["black"],
                 font=("Courier",8,"bold"), width=2,
                 relief="raised", bd=1).pack(side="right", padx=1, pady=2)
    body = tk.Frame(outer, bg=body_bg)
    body.pack(fill="both", expand=True)
    return outer, body

def make_output(parent, height=12):
    frame, inner = px_frame(parent, color=C["teal_dark"], bg=C["output_bg"], bd=2)
    frame.pack(fill="both", expand=True, padx=16, pady=(4,10))
    ysb = tk.Scrollbar(inner, bg=C["bg_card"], troughcolor=C["bg_dark"])
    ysb.pack(side="right", fill="y")
    xsb = tk.Scrollbar(inner, orient="horizontal", bg=C["bg_card"])
    xsb.pack(side="bottom", fill="x")
    txt = tk.Text(inner, bg=C["output_bg"], fg=C["output_fg"],
                  font=("Courier",10), relief="flat", bd=0, height=height,
                  wrap="none", yscrollcommand=ysb.set,
                  xscrollcommand=xsb.set, state="disabled",
                  selectbackground=C["teal_dark"])
    txt.pack(fill="both", expand=True, padx=4, pady=4)
    ysb.config(command=txt.yview); xsb.config(command=txt.xview)
    return txt

def set_out(txt, s):
    txt.config(state="normal"); txt.delete("1.0","end")
    txt.insert("end", s); txt.config(state="disabled")

def input_row(parent, lbl, placeholder=""):
    row = tk.Frame(parent, bg=C["bg_dark"])
    row.pack(fill="x", padx=60, pady=3)
    tk.Label(row, text=lbl, bg=C["bg_dark"], fg=C["sand"],
             font=pf(10,True), width=15, anchor="e").pack(side="left")
    frame, inner = px_frame(row, color=C["teal_dark"], bg=C["bg_card"], bd=2)
    frame.pack(side="left", fill="x", expand=True, padx=(6,0))
    entry = tk.Entry(inner, bg=C["bg_card"], fg=C["muted"],
                     insertbackground=C["teal"], font=pf(11),
                     relief="flat", bd=0)
    entry.pack(fill="x", padx=6, pady=4)
    if placeholder:
        entry.insert(0, placeholder)
        def on_in(e, en=entry, ph=placeholder):
            if en.get()==ph: en.delete(0,"end"); en.config(fg=C["white"])
        def on_out(e, en=entry, ph=placeholder):
            if en.get()=="": en.insert(0,ph); en.config(fg=C["muted"])
        entry.bind("<FocusIn>",  on_in)
        entry.bind("<FocusOut>", on_out)
    return entry

def get_field(entry, placeholder=""):
    v = entry.get()
    return "" if v == placeholder else v

# ══════════════════════════════════════════════════════════════════
#  PIXEL BUTTON
# ══════════════════════════════════════════════════════════════════
class PixelBtn(tk.Button):
    def __init__(self, master, text, cmd, bg=None, fg=None, fs=13, w=None, **kw):
        bg = bg or C["btn_num"]; fg = fg or C["white"]
        super().__init__(master, text=text, command=cmd,
                         bg=bg, fg=fg, font=pf(fs,True),
                         activebackground=self._lt(bg), activeforeground=C["white"],
                         relief="flat", bd=0, cursor="hand2", padx=4, pady=4,
                         **({} if w is None else {"width":w}), **kw)
        self._bg=bg
        self.bind("<Enter>", lambda e: self.config(bg=self._lt(bg)))
        self.bind("<Leave>", lambda e: self.config(bg=bg))

    @staticmethod
    def _lt(h):
        r=min(255,int(h[1:3],16)+40); g=min(255,int(h[3:5],16)+40); b=min(255,int(h[5:7],16)+40)
        return f"#{r:02x}{g:02x}{b:02x}"

# ══════════════════════════════════════════════════════════════════
#  CANVAS PIXEL LANDSCAPE
# ══════════════════════════════════════════════════════════════════
def draw_landscape(canvas, W, H):
    canvas.delete("all")
    # Sky
    canvas.create_rectangle(0,0,W,int(H*0.62), fill="#7ec8e3", outline="")
    # Sky gradient bands
    for i,col in enumerate(["#8ed4ec","#7ec8e3","#6ebcd8","#5eb0cc"]):
        y0=int(H*i*0.12); y1=int(H*(i+1)*0.12)
        canvas.create_rectangle(0,y0,W,y1, fill=col, outline="")

    # Sun
    sx,sy,sr = int(W*0.74),int(H*0.13),24
    canvas.create_oval(sx-sr,sy-sr,sx+sr,sy+sr, fill="#ffe060",outline="#f0b820",width=2)
    for ang in range(0,360,45):
        rad=math.radians(ang)
        x1=sx+int((sr+5)*math.cos(rad)); y1=sy+int((sr+5)*math.sin(rad))
        x2=sx+int((sr+13)*math.cos(rad)); y2=sy+int((sr+13)*math.sin(rad))
        canvas.create_line(x1,y1,x2,y2, fill="#ffd040",width=3)

    # Clouds
    def cloud(cx,cy):
        blocks=[(cx,cy+6,24,10),(cx+10,cy,32,14),(cx+28,cy+6,24,10)]
        for bx,by,bw,bh in blocks:
            canvas.create_rectangle(bx,by,bx+bw,by+bh, fill="white",outline="#e0e8f0",width=1)
    cloud(30,28); cloud(155,18); cloud(265,35); cloud(410,22)

    # Pixel sparkles (top right)
    for px2,py2 in [(310,28),(338,16),(322,42),(356,32),(345,20)]:
        for dx,dy in [(0,-4),(0,4),(-4,0),(4,0)]:
            canvas.create_rectangle(px2+dx,py2+dy,px2+dx+2,py2+dy+2,fill="#ffe8a0",outline="")
        canvas.create_rectangle(px2,py2,px2+3,py2+3,fill="white",outline="")

    # Mountains back
    pts_back=[(0,int(H*0.55)),(int(W*0.05),int(H*0.34)),(int(W*0.14),int(H*0.44)),
              (int(W*0.22),int(H*0.29)),(int(W*0.32),int(H*0.41)),(int(W*0.42),int(H*0.30)),
              (int(W*0.50),int(H*0.43)),(int(W*0.60),int(H*0.33)),(int(W*0.70),int(H*0.44)),
              (int(W*0.82),int(H*0.31)),(int(W*0.91),int(H*0.42)),(W,int(H*0.36)),(W,int(H*0.55))]
    canvas.create_polygon(pts_back, fill="#7a8fa0", outline="")

    # Mountains front
    pts_front=[(0,int(H*0.60)),(int(W*0.08),int(H*0.44)),(int(W*0.18),int(H*0.54)),
               (int(W*0.28),int(H*0.40)),(int(W*0.38),int(H*0.51)),(int(W*0.48),int(H*0.39)),
               (int(W*0.57),int(H*0.50)),(int(W*0.67),int(H*0.42)),(int(W*0.77),int(H*0.52)),
               (int(W*0.87),int(H*0.43)),(int(W*0.95),int(H*0.51)),(W,int(H*0.47)),(W,int(H*0.60))]
    canvas.create_polygon(pts_front, fill="#9ab0c0", outline="")

    # Ground
    gy=int(H*0.60)
    canvas.create_rectangle(0,gy,W,H, fill="#3a6b40", outline="")
    canvas.create_rectangle(0,gy,W,gy+8, fill="#5aab60", outline="")
    # ground detail strips
    canvas.create_rectangle(0,gy+8,W,gy+14, fill="#4a9050", outline="")

    # Trees
    def tree(tx,ty,col1="#2d5e30",col2="#3a7840"):
        canvas.create_rectangle(tx-3,ty,tx+3,ty+14, fill="#5a3820",outline="")
        for i,(lw,lh) in enumerate([(20,10),(16,10),(12,10)]):
            ly=ty-i*8
            c=col2 if i%2==0 else col1
            canvas.create_rectangle(tx-lw//2,ly-lh,tx+lw//2,ly, fill=c,outline="")
    for tx in [40,82,128,185,230,W-55,W-98,W-145,W-195]:
        tree(tx, gy+2)

    # Rocks
    for rx,ry in [(18,gy+10),(W-28,gy+12),(W//2-35,gy+16),(W//2+60,gy+11)]:
        canvas.create_oval(rx,ry,rx+20,ry+11, fill="#7a7a8a",outline="#5a5a6a",width=1)

    # Flowers
    for gx in range(8,W-8,13):
        gy2=gy+9+(gx%8)
        col=["#e84070","#e8e040","#e8a030","#60c0e0","#e060e0"][gx%5]
        canvas.create_oval(gx,gy2,gx+5,gy2+5,fill=col,outline="")

    # === DECORATIVE ITEMS ===

    # Pixel FOLDER bottom-right
    fx,fy=W-62,H-60
    canvas.create_rectangle(fx,fy+10,fx+48,fy+42,fill="#e8b830",outline="#c09020",width=2)
    canvas.create_rectangle(fx,fy+5,fx+20,fy+12,fill="#e8c840",outline="#c09020",width=1)

    # Pixel HEART bottom-left
    hx,hy=18,H-58
    for dx,dy in [(1,0),(2,0),(0,1),(1,1),(2,1),(3,1),(0,2),(1,2),(2,2),(3,2),(1,3),(2,3),(2,4)]:
        canvas.create_rectangle(hx+dx*6,hy+dy*6,hx+dx*6+5,hy+dy*6+5,fill="#e040a0",outline="")

    # Pixel GAMEPAD
    gpx,gpy=W-82,H-88
    canvas.create_oval(gpx,gpy,gpx+40,gpy+26,fill="#c0c0c0",outline="#808080",width=2)
    for dx2,dy2 in [(5,10),(9,6),(9,14),(13,10)]:
        canvas.create_rectangle(gpx+dx2,gpy+dy2,gpx+dx2+4,gpy+dy2+4,fill="#505050",outline="")
    for dx2,dy2,c in [(24,7,"#e03030"),(28,11,"#30a030"),(20,11,"#3060e0"),(24,15,"#e0c030")]:
        canvas.create_oval(gpx+dx2,gpy+dy2,gpx+dx2+5,gpy+dy2+5,fill=c,outline="")

    # Pixel CURSOR arrow top-left
    cur_pts=[12,42, 12,54, 15,51, 17,57, 20,56, 18,50, 22,50]
    canvas.create_polygon(cur_pts,fill="white",outline="#404040",width=1)

    # Pixel stars/sparkle near cursor
    for px3,py3 in [(40,15),(60,25),(52,8)]:
        canvas.create_text(px3,py3,text="✦",fill="#ffe8a0",font=("Courier",10,"bold"))


# ══════════════════════════════════════════════════════════════════
#  MAIN APPLICATION
# ══════════════════════════════════════════════════════════════════
class NumericalCalcApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Numerical Calculator")
        self.configure(bg=C["bg_os"])
        self.geometry("900x680")
        self.minsize(860,640)
        self.resizable(True,True)
        self._cur="0"; self._stored=0.0; self._op=""; self._fresh=True; self._expr_str=""
        self._show_loading()

    # ──────────────────────────────────────────────
    #  LOADING SCREEN
    # ──────────────────────────────────────────────
    def _show_loading(self):
        self.load_frame = tk.Frame(self, bg=C["bg_os"])
        self.load_frame.place(relwidth=1, relheight=1)

        # Desktop background canvas
        bg_canvas = tk.Canvas(self.load_frame, bg=C["bg_os"], highlightthickness=0)
        bg_canvas.place(relwidth=1, relheight=1)
        self.after(60, lambda: self._draw_desktop(bg_canvas))

        # Center container
        center = tk.Frame(self.load_frame, bg=C["bg_os"])
        center.place(relx=0.5, rely=0.5, anchor="center")

        # Loading bar window
        load_outer, load_body = win_frame(center, "NUMERICAL_CALC.EXE",
                                           title_bg=C["win_title"], body_bg="#000010")
        load_outer.pack(pady=(0,14))
        tk.Label(load_body, text="LOADING...", bg="#000010", fg=C["teal"],
                 font=pf(12,True)).pack(pady=(12,6))
        bar_bg = tk.Frame(load_body, bg="#001830", width=360, height=22,
                          relief="sunken", bd=2)
        bar_bg.pack(padx=20, pady=(0,12)); bar_bg.pack_propagate(False)
        self._bar_fill = tk.Frame(bar_bg, bg=C["teal"], width=0, height=18)
        self._bar_fill.place(x=0,y=2)
        self._bar_pct = tk.Label(bar_bg, text="0%", bg="#001830", fg=C["teal"],
                                  font=pf(8,True))
        self._bar_pct.place(relx=0.5, rely=0.5, anchor="center")

        self._animate_bar(0, load_outer, center)

    def _draw_desktop(self, canvas):
        self.update_idletasks()
        W=canvas.winfo_width() or 900; H=canvas.winfo_height() or 680
        # dot grid
        for x in range(0,W,30):
            for y in range(0,H,30):
                canvas.create_rectangle(x,y,x+2,y+2,fill="#6888a8",outline="")
        # desktop icons
        icons=[("CALC\n.EXE",C["gold"],20,20),("NOTES\n.TXT",C["green_px"],20,100),
               ("GROUP\n  1",C["teal"],20,180),("TRASH",C["red_px"],W-70,20)]
        for lbl,col,ix,iy in icons:
            canvas.create_rectangle(ix,iy,ix+36,iy+30,fill=col,outline="white",width=1)
            canvas.create_text(ix+18,iy+44,text=lbl,fill="white",font=("Courier",7,"bold"),justify="center")
        # taskbar
        canvas.create_rectangle(0,H-30,W,H,fill="#000080",outline="")
        canvas.create_rectangle(2,H-26,80,H-4,fill="#1080c0",outline="#80c0ff",width=1)
        canvas.create_text(41,H-15,text="▶  START",fill="white",font=("Courier",9,"bold"))

    def _animate_bar(self, pct, load_outer, center):
        if pct <= 100:
            fw=int(360*pct/100)
            self._bar_fill.config(width=max(1,fw))
            self._bar_pct.config(text=f"{pct}%")
            if pct<40: self._bar_fill.config(bg=C["teal"])
            elif pct<75: self._bar_fill.config(bg=C["gold"])
            else: self._bar_fill.config(bg=C["green_px"])
            self.after(22 if pct<80 else 38,
                       lambda: self._animate_bar(pct+2, load_outer, center))
        else:
            self.after(350, lambda: self._show_start(load_outer, center))

    def _show_start(self, load_outer, center):
        load_outer.destroy()
        self._build_start(center)

    # ──────────────────────────────────────────────
    #  START SCREEN  (landscape.exe style)
    # ──────────────────────────────────────────────
    def _build_start(self, parent):
        # Outer window chrome
        win_outer, win_body = win_frame(parent, "LANDSCAPE.EXE",
                                         title_bg=C["win_title"], body_bg="#000000")
        win_outer.pack()

        # Canvas — pixel landscape
        canvas = tk.Canvas(win_body, width=700, height=340,
                            bg=C["sky"], highlightthickness=0)
        canvas.pack()
        self.after(10, lambda: draw_landscape(canvas, 700, 340))

        # ── START button (on canvas, centered) ──
        start_outer = tk.Frame(canvas, bg=C["black"], padx=3, pady=3,
                                cursor="hand2")
        start_outer.place(relx=0.5, rely=0.42, anchor="center")
        start_mid = tk.Frame(start_outer, bg=C["green_dark"], padx=2, pady=2)
        start_mid.pack()
        self._start_lbl = tk.Label(start_mid, text="  START  ",
                                    bg=C["green_btn"], fg=C["white"],
                                    font=pf(22,True), cursor="hand2",
                                    padx=20, pady=10)
        self._start_lbl.pack()
        for w in [start_outer, start_mid, self._start_lbl]:
            w.bind("<Button-1>", lambda e: self._launch())
        self._start_lbl.bind("<Enter>", lambda e: self._start_lbl.config(bg=C["green_dark"]))
        self._start_lbl.bind("<Leave>", lambda e: self._start_lbl.config(bg=C["green_btn"]))
        self._blink(True)

        # ── WARNING dialog (on canvas, bottom-left) ──
        warn_outer, warn_body = win_frame(canvas, "WARNING",
                                           title_bg="#800000", body_bg=C["win_body"])
        warn_outer.place(x=8, rely=0.65)
        tk.Label(warn_body, text="DO YOU WANT\nTO GO BACK ?",
                 bg=C["win_body"], fg=C["black"],
                 font=pf(8,True), justify="left").pack(padx=8, pady=(4,2))
        br = tk.Frame(warn_body, bg=C["win_body"]); br.pack(pady=(0,4))
        for lbl in ["Yes","No"]:
            tk.Button(br, text=lbl, bg=C["bg_win"], fg=C["black"],
                      font=pf(8,True), relief="raised", bd=2,
                      padx=8, pady=1).pack(side="left", padx=3)

        # ── Info panel (below canvas) ──
        info = tk.Frame(win_body, bg=C["bg_dark"])
        info.pack(fill="x")

        # App title row
        title_row = tk.Frame(info, bg=C["bg_dark"])
        title_row.pack(fill="x", padx=16, pady=(10,2))
        tk.Label(title_row, text="◈", bg=C["bg_dark"], fg=C["gold"],
                 font=pf(14,True)).pack(side="left")
        tk.Label(title_row, text="  NUMERICAL CALCULATOR",
                 bg=C["bg_dark"], fg=C["gold"],
                 font=pf(14,True)).pack(side="left")
        # version badge
        ver_f = tk.Frame(title_row, bg=C["win_title"], padx=6, pady=2)
        ver_f.pack(side="right")
        tk.Label(ver_f, text="v1.0", bg=C["win_title"], fg=C["white"],
                 font=pf(8,True)).pack()

        # Pixel rainbow divider
        div = tk.Frame(info, bg=C["bg_dark"], height=4)
        div.pack(fill="x", padx=16, pady=2)
        for i,col in enumerate([C["teal"],C["gold"],C["green_px"],C["orange"],
                                  C["purple"],C["red_px"],C["teal"],C["sand"]]*20):
            tk.Frame(div, bg=col, width=12, height=4).pack(side="left")

        # Group box
        grp_outer = tk.Frame(info, bg=C["teal_dark"], padx=2, pady=2)
        grp_outer.pack(fill="x", padx=16, pady=6)
        grp_inner = tk.Frame(grp_outer, bg=C["bg_card"])
        grp_inner.pack(fill="x")

        gleft = tk.Frame(grp_inner, bg=C["bg_card"])
        gleft.pack(side="left", padx=12, pady=8)
        tk.Label(gleft, text="GROUP 1", bg=C["bg_card"], fg=C["teal"],
                 font=pf(11,True)).pack(anchor="w")
        tk.Label(gleft, text="Numerical Methods", bg=C["bg_card"], fg=C["muted"],
                 font=pf(8)).pack(anchor="w")

        # vertical pixel divider
        tk.Frame(grp_inner, bg=C["teal_dark"], width=2).pack(side="left", fill="y", pady=4)

        gright = tk.Frame(grp_inner, bg=C["bg_card"])
        gright.pack(side="left", padx=12, pady=8, fill="x", expand=True)
        for m in ["Jay Han Louie's Villaflor",
                  "Queenie Kaye Villaflor",
                  "Sonnygreg Del Parto"]:
            row = tk.Frame(gright, bg=C["bg_card"])
            row.pack(anchor="w", pady=1)
            tk.Label(row, text="◆", bg=C["bg_card"], fg=C["gold"],
                     font=pf(9)).pack(side="left")
            tk.Label(row, text=f"  {m}", bg=C["bg_card"], fg=C["text"],
                     font=pf(9)).pack(side="left")

        # Bottom tagline
        bot = tk.Frame(info, bg=C["bg_dark"])
        bot.pack(fill="x", padx=16, pady=(0,8))
        tk.Label(bot, text="Basic Arithmetic  ·  Taylor Series  ·  Bisection  ·  Newton-Raphson",
                 bg=C["bg_dark"], fg=C["muted"], font=pf(8)).pack(side="left")
        tk.Label(bot, text="@GROUP1", bg=C["bg_dark"], fg=C["teal"],
                 font=pf(8,True)).pack(side="right")

    def _blink(self, on):
        if not hasattr(self,'_start_lbl'): return
        try:
            self._start_lbl.config(fg=C["white"] if on else C["green_dark"])
            self.after(560, lambda: self._blink(not on))
        except: pass

    def _launch(self):
        self.load_frame.destroy()
        self.configure(bg=C["bg_dark"])
        self.geometry("960x740")
        self._build_calculator()

    # ══════════════════════════════════════════════
    #  CALCULATOR
    # ══════════════════════════════════════════════
    def _build_calculator(self):
        # Title bar
        top = tk.Frame(self, bg=C["win_title"])
        top.pack(fill="x")
        tk.Label(top, text=" ◈  NUMERICAL CALCULATOR  —  Group 1",
                 bg=C["win_title"], fg=C["white"],
                 font=pf(11,True)).pack(side="left", padx=12, pady=6)
        tk.Button(top, text=" ◀ MENU ", bg=C["red_px"], fg=C["white"],
                  font=pf(9,True), relief="flat", cursor="hand2",
                  command=self._go_back).pack(side="right", padx=8, pady=4)
        tk.Label(top, text="GROUP 1", bg=C["win_title"], fg=C["muted"],
                 font=pf(9)).pack(side="right", padx=8)

        # Rainbow bar
        rbar = tk.Frame(self, bg=C["bg_dark"], height=5)
        rbar.pack(fill="x")
        for col in ([C["teal"],C["gold"],C["green_px"],C["orange"],C["purple"],C["red_px"]]*40):
            tk.Frame(rbar, bg=col, width=11, height=5).pack(side="left")

        # Notebook
        style = ttk.Style(self)
        style.theme_use("default")
        style.configure("Pixel.TNotebook",
                         background=C["bg_dark"], borderwidth=0, tabmargins=[2,2,2,0])
        style.configure("Pixel.TNotebook.Tab",
                         background=C["bg_card"], foreground=C["muted"],
                         font=("Courier",10,"bold"), padding=[18,8], borderwidth=0)
        style.map("Pixel.TNotebook.Tab",
                  background=[("selected",C["win_title"])],
                  foreground=[("selected",C["gold"])])

        nb = ttk.Notebook(self, style="Pixel.TNotebook")
        nb.pack(fill="both", expand=True, padx=10, pady=8)
        nb.add(self._tab_basic(nb),  text="⊞  Basic")
        nb.add(self._tab_approx(nb), text="≈  Approx / Error")
        nb.add(self._tab_bisect(nb), text="⊘  Bisection")
        nb.add(self._tab_newton(nb), text="∂  Newton-Raphson")

    def _go_back(self):
        for w in self.winfo_children(): w.destroy()
        self.configure(bg=C["bg_os"])
        self.geometry("900x680")
        self._show_loading()

    # ── shared helpers ──
    def _sec(self, parent, text, col=None):
        col = col or C["teal"]
        tk.Frame(parent, bg=col, height=2).pack(fill="x", padx=60, pady=(10,0))
        tk.Label(parent, text=f" {text} ", bg=C["bg_dark"], fg=col,
                 font=pf(11,True)).pack(pady=(2,6))

    def _formula(self, parent, lines, bc=None):
        bc = bc or C["teal"]
        f, inner = px_frame(parent, color=bc, bg=C["bg_card"], bd=2)
        f.pack(fill="x", padx=60, pady=(0,8))
        for text, col in lines:
            tk.Label(inner, text=text, bg=C["bg_card"], fg=col,
                     font=pf(10), anchor="w").pack(fill="x", padx=10, pady=2)

    # ══════════════════════════════════════════════
    #  TAB 1 — BASIC
    # ══════════════════════════════════════════════
    def _tab_basic(self, parent):
        tab = tk.Frame(parent, bg=C["bg_dark"])

        # Display
        disp_out, disp_in = px_frame(tab, color=C["teal"], bg=C["bg_card"], bd=3)
        disp_out.pack(fill="x", padx=80, pady=(18,10))
        self._basic_expr_var = tk.StringVar(value="")
        self._basic_disp_var = tk.StringVar(value="0")
        tk.Label(disp_in, textvariable=self._basic_expr_var,
                 bg=C["bg_card"], fg=C["muted"],
                 font=pf(9), anchor="e").pack(fill="x", padx=14, pady=(6,0))
        tk.Label(disp_in, textvariable=self._basic_disp_var,
                 bg=C["bg_card"], fg=C["white"],
                 font=pf(34,True), anchor="e").pack(fill="x", padx=14, pady=(0,10))

        # Buttons (centered)
        grid_wrap = tk.Frame(tab, bg=C["bg_dark"])
        grid_wrap.pack()
        grid = tk.Frame(grid_wrap, bg=C["bg_dark"])
        grid.pack(padx=80)

        layout = [
            [("AC",C["btn_clr"]),  ("±",C["btn_op"]),  ("%",C["btn_op"]),  ("÷",C["btn_op"])],
            [("7",C["btn_num"]),   ("8",C["btn_num"]),  ("9",C["btn_num"]),  ("×",C["btn_op"])],
            [("4",C["btn_num"]),   ("5",C["btn_num"]),  ("6",C["btn_num"]),  ("−",C["btn_op"])],
            [("1",C["btn_num"]),   ("2",C["btn_num"]),  ("3",C["btn_num"]),  ("+",C["btn_op"])],
            [("0",C["btn_num"],2), (".",C["btn_num"]),   ("=",C["btn_eq"])],
        ]
        for r,row in enumerate(layout):
            col=0
            for item in row:
                lbl,bg = item[0],item[1]
                span = item[2] if len(item)>2 else 1
                b = PixelBtn(grid, lbl, lambda k=lbl: self._basic_press(k),
                             bg=bg, fs=16, w=6)
                b.grid(row=r, column=col, columnspan=span,
                       padx=5, pady=5, sticky="nsew", ipadx=12, ipady=12)
                col += span
        for i in range(4): grid.columnconfigure(i, weight=1)
        return tab

    def _basic_press(self, key):
        s=self
        if key=="AC":
            s._cur="0";s._stored=0;s._op="";s._fresh=True;s._expr_str=""
        elif key=="±":
            s._cur=s._cur.lstrip("-") if s._cur.startswith("-") else ("0" if s._cur=="0" else "-"+s._cur)
        elif key=="%":
            try: s._cur=str(float(s._cur)/100)
            except: pass
        elif key==".":
            if "." not in s._cur: s._cur+="."; s._fresh=False
        elif key in ("+","−","×","÷"):
            if s._op and not s._fresh: self._basic_apply()
            s._stored=float(s._cur); s._op=key; s._fresh=True
            s._expr_str=self._fmt(s._stored)+" "+key
        elif key=="=":
            if s._op:
                s._expr_str+=f" {s._cur} ="
                self._basic_apply(); s._op=""
                s._expr_str=s._cur+"  ←"
        else:
            s._cur=key if s._fresh else ("" if s._cur=="0" else s._cur)+key
            s._fresh=False
        self._basic_expr_var.set(s._expr_str)
        self._basic_disp_var.set(s._cur)

    def _basic_apply(self):
        b=float(self._cur); op=self._op
        r=(self._stored+b if op=="+" else self._stored-b if op=="−"
           else self._stored*b if op=="×"
           else(float("nan") if b==0 else self._stored/b))
        self._cur="Error" if math.isnan(r) else self._fmt(r); self._fresh=True

    def _fmt(self,n):
        if not math.isfinite(n): return "Error"
        return str(int(n)) if n==int(n) else str(round(n,10))

    # ══════════════════════════════════════════════
    #  TAB 2 — APPROX / ERROR
    # ══════════════════════════════════════════════
    def _tab_approx(self, parent):
        tab = tk.Frame(parent, bg=C["bg_dark"])
        self._sec(tab, "TAYLOR SERIES  —  eˣ  Approximation & Truncation Error", C["teal"])
        self._formula(tab,[
            ("  eˣ  =  1 + x + x²/2! + x³/3! + x⁴/4! + ...", C["sand"]),
            ("  Truncation Error  =  | True Value − Approximation |", C["muted"]),
        ], C["teal"])
        self._ax = input_row(tab, "x =", "e.g.  1.5")
        self._an = input_row(tab, "Terms (n) =", "e.g.  6")
        PixelBtn(tab, "▶  CALCULATE APPROXIMATION", self._calc_approx,
                 bg=C["teal_dark"], fg=C["white"], fs=11
                 ).pack(pady=8, padx=60, fill="x")
        self._approx_out = make_output(tab, height=13)
        return tab

    def _calc_approx(self):
        try:
            x=float(get_field(self._ax,"e.g.  1.5"))
            n=int(get_field(self._an,"e.g.  6"))
            if n<1: raise ValueError("n must be >= 1")
        except Exception as e:
            set_out(self._approx_out,f"ERROR: {e}"); return
        tv=math.exp(x); ap=0.0; fact=1
        rows=[f"  x = {x}   |   Terms = {n}\n",
              f"  {'Term':<6}  {'Approximation':<22}  {'True Value':<20}  Truncation Error",
              "  "+"─"*72]
        for i in range(n):
            if i>0: fact*=i
            ap+=(x**i)/fact
            rows.append(f"  {i+1:<6}  {ap:<22.10f}  {tv:<20.10f}  {abs(tv-ap):.10e}")
        rows+=["",
               f"  ► True value  e^{x}  =  {tv:.12f}",
               f"  ► Approximation      =  {ap:.12f}",
               f"  ► Truncation Error   =  {abs(tv-ap):.10e}"]
        set_out(self._approx_out,"\n".join(rows))

    # ══════════════════════════════════════════════
    #  TAB 3 — BISECTION
    # ══════════════════════════════════════════════
    def _tab_bisect(self, parent):
        tab = tk.Frame(parent, bg=C["bg_dark"])
        self._sec(tab, "BISECTION METHOD  —  Root Finding", C["gold"])
        self._formula(tab,[
            ("  Condition:  f(a) · f(b) < 0   |   (b − a) / 2ⁿ  < δ", C["sand"]),
            ("  Syntax: x^2,  sin(x),  cos(x),  exp(x),  log(x),  sqrt(x)", C["muted"]),
        ], C["gold"])
        self._bfx   = input_row(tab, "f(x) =",      "e.g.  x^3 - x - 2")
        self._ba    = input_row(tab, "a =",          "lower bound e.g.  1")
        self._bb    = input_row(tab, "b =",          "upper bound e.g.  2")
        self._biter = input_row(tab, "Iterations =", "e.g.  10")
        PixelBtn(tab, "▶  FIND ROOT  ( BISECTION )", self._calc_bisect,
                 bg=C["gold_dark"], fg=C["black"], fs=11
                 ).pack(pady=8, padx=60, fill="x")
        self._bisect_out = make_output(tab, height=11)
        return tab

    def _calc_bisect(self):
        try:
            expr  = get_field(self._bfx,"e.g.  x^3 - x - 2")
            a     = float(get_field(self._ba,"lower bound e.g.  1"))
            b     = float(get_field(self._bb,"upper bound e.g.  2"))
            iters = int(get_field(self._biter,"e.g.  10"))
            if not expr: raise ValueError("Enter f(x).")
            if a>=b: raise ValueError("a must be less than b.")
            if iters<1: raise ValueError("Iterations must be >= 1.")
        except Exception as e:
            set_out(self._bisect_out,f"ERROR: {e}"); return
        try: fa=eval_expr(expr,a); fb=eval_expr(expr,b)
        except ValueError as e:
            set_out(self._bisect_out,f"ERROR: {e}"); return
        if fa*fb>0:
            set_out(self._bisect_out,
                f"ERROR: f(a) and f(b) must have OPPOSITE signs.\n"
                f"  f({a}) = {fa:.6f}\n  f({b}) = {fb:.6f}\n  Try a different interval.")
            return
        rows=[f"  f(x) = {expr}   |   a={a}  b={b}  iters={iters}\n",
              f"  {'Iter':<6}  {'a':<14}  {'b':<14}  {'c (midpt)':<14}  {'f(a)':<14}  {'f(c)':<14}  |b-a|/2",
              "  "+"─"*88]
        mids=[]; c=a
        for i in range(1,iters+1):
            c=(a+b)/2.0
            try: fc=eval_expr(expr,c)
            except ValueError as e:
                set_out(self._bisect_out,f"ERROR: {e}"); return
            err=abs(b-a)/2.0
            rows.append(f"  {i:<6}  {a:<14.8f}  {b:<14.8f}  {c:<14.8f}  {fa:<14.7f}  {fc:<14.7f}  {err:.7f}")
            mids.append(c)
            if abs(fc)<1e-14: break
            if fa*fc<0: b=c; fb=fc
            else:       a=c; fa=fc
        cr=c; r3=lambda v:round(v,3)
        for i in range(2,len(mids)):
            if r3(mids[i])==r3(mids[i-1])==r3(mids[i-2]):
                cr=mids[i]; break
        try: froot=eval_expr(expr,cr)
        except: froot=float("nan")
        rows+=["",
               f"  ► Approximate root   ≈  {cr:.10f}",
               f"  ► f(root)            ≈  {froot:.10f}",
               f"  ► Iterations done     =  {len(mids)}"]
        set_out(self._bisect_out,"\n".join(rows))

    # ══════════════════════════════════════════════
    #  TAB 4 — NEWTON-RAPHSON
    # ══════════════════════════════════════════════
    def _tab_newton(self, parent):
        tab = tk.Frame(parent, bg=C["bg_dark"])
        self._sec(tab, "NEWTON-RAPHSON METHOD  —  Root Finding", C["green_px"])
        self._formula(tab,[
            ("  x(n+1)  =  xn  −  f(xn) / f'(xn)", C["sand"]),
            ("  Syntax: x^2,  sin(x),  cos(x),  exp(x),  log(x),  sqrt(x),  3*x^2-1", C["muted"]),
        ], C["green_px"])
        self._nfx   = input_row(tab, "f(x) =",       "e.g.  x^3 - x - 2")
        self._ndf   = input_row(tab, "f'(x) =",      "e.g.  3*x^2 - 1")
        self._nx0   = input_row(tab, "x0 =",         "initial guess e.g.  1.5")
        self._niter = input_row(tab, "Iterations =",  "e.g.  5")
        PixelBtn(tab, "▶  FIND ROOT  ( NEWTON-RAPHSON )", self._calc_newton,
                 bg=C["green_dark"], fg=C["white"], fs=11
                 ).pack(pady=8, padx=60, fill="x")
        self._newton_out = make_output(tab, height=11)
        return tab

    def _calc_newton(self):
        try:
            f     = get_field(self._nfx,"e.g.  x^3 - x - 2")
            df    = get_field(self._ndf,"e.g.  3*x^2 - 1")
            x     = float(get_field(self._nx0,"initial guess e.g.  1.5"))
            iters = int(get_field(self._niter,"e.g.  5"))
            if not f or not df: raise ValueError("Enter both f(x) and f'(x).")
            if iters<1: raise ValueError("Iterations must be >= 1.")
        except Exception as e:
            set_out(self._newton_out,f"ERROR: {e}"); return
        hdr="f'(xn)"
        rows=[f"  f(x) = {f}   |   f'(x) = {df}   |   x0={x}  iters={iters}\n",
              f"  {'Iter':<6}  {'xn':<16}  {'f(xn)':<16}  {hdr:<16}  {'xn+1':<16}  |xn+1 - xn|",
              "  "+"─"*84]
        lxn=x
        for i in range(1,iters+1):
            try: fx=eval_expr(f,x); dfx=eval_expr(df,x)
            except ValueError as e:
                set_out(self._newton_out,f"ERROR: {e}"); return
            if abs(dfx)<1e-14:
                set_out(self._newton_out,
                    f"ERROR: f'(x) ≈ 0 at x={x:.8f}  —  cannot divide by zero."); return
            xn=x-fx/dfx; err=abs(xn-x)
            rows.append(f"  {i:<6}  {x:<16.9f}  {fx:<16.9f}  {dfx:<16.9f}  {xn:<16.9f}  {err:.9f}")
            lxn=xn; x=xn
        rows+=["",
               f"  ► Approximate root   ≈  {lxn:.12f}",
               f"  ► f(root)            ≈  {lxn:.12f}",
               f"  ► Iterations done     =  {iters}"]
        set_out(self._newton_out,"\n".join(rows))


# ══════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    app = NumericalCalcApp()
    app.mainloop()
