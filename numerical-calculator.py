"""
Numerical Methods Calculator
Group 1: Jay Han Louie's Villaflor, Queenie Kaye Villaflor, Sonnygreg Del Parto
Pixel-art RPG theme — Tkinter
"""

import tkinter as tk
from tkinter import ttk, font as tkfont
import math
import re

# ══════════════════════════════════════════════════════════════════
#  THEME PALETTE  (drawn from the RPG screenshot)
# ══════════════════════════════════════════════════════════════════
C = {
    "bg_dark":    "#1a1a2e",   # deep navy — sky/void
    "bg_mid":     "#16213e",   # panel background
    "bg_card":    "#0f3460",   # card/inset
    "teal":       "#4ecdc4",   # teal nameplate border
    "teal_dark":  "#2a9d8f",   # darker teal
    "gold":       "#f4a261",   # gold buttons (START)
    "gold_dark":  "#e76f51",   # hover gold
    "sand":       "#e9c46a",   # warm sand / text highlight
    "arrow":      "#d4a853",   # arrow button color
    "text":       "#f5f5dc",   # beige text
    "muted":      "#8ecae6",   # muted blue-grey
    "green_px":   "#52b788",   # pixel green accent
    "red_px":     "#e63946",   # pixel red
    "border":     "#4ecdc4",   # border
    "white":      "#ffffff",
    "black":      "#0d0d0d",
    "output_bg":  "#0a1628",   # output area bg
    "output_fg":  "#a8dadc",   # output text
    "btn_num":    "#1d3557",
    "btn_op":     "#457b9d",
    "btn_eq":     "#e9c46a",
    "btn_clr":    "#e63946",
}

# ══════════════════════════════════════════════════════════════════
#  PIXEL FONTS via system fonts (closest available)
# ══════════════════════════════════════════════════════════════════
def pf(size, bold=False):
    """Pixel-ish font — uses Courier Bold as closest monospace pixel font."""
    w = "bold" if bold else "normal"
    return ("Courier", size, w)

def sf(size, bold=False):
    w = "bold" if bold else "normal"
    return ("Courier", size, w)

# ══════════════════════════════════════════════════════════════════
#  EXPRESSION EVALUATOR
# ══════════════════════════════════════════════════════════════════
def eval_expr(raw, x):
    e = str(raw).strip()
    e = e.replace("−", "-").replace("×", "*").replace("÷", "/")
    e = e.lower().replace(" ", "")
    e = re.sub(r'\bpi\b', str(math.pi), e)
    # standalone e
    e = re.sub(r'\be\b(?![a-z(])', str(math.e), e)
    # trig / math functions
    for fn in ['sinh','cosh','tanh','asin','acos','atan','sin','cos','tan','exp','log','sqrt','abs']:
        e = re.sub(r'\b' + fn + r'\b', 'math.' + fn, e)
    # implicit multiplication: 2x → 2*x
    e = re.sub(r'(\d)(x)', r'\1*\2', e)
    e = re.sub(r'(\d)\(', r'\1*(', e)
    e = re.sub(r'\)\(', r')*(', e)
    e = re.sub(r'\)(x)', r')*\1', e)
    # replace x
    e = e.replace('x', f'({x})')
    # power
    e = e.replace('^', '**')
    try:
        result = eval(e, {"__builtins__": {}, "math": math})
        if not isinstance(result, (int, float)) or math.isnan(result):
            raise ValueError("Not a number")
        return float(result)
    except Exception:
        raise ValueError(f'Cannot evaluate: "{raw}"  →  Tip: use * for multiply, ^ for power')

# ══════════════════════════════════════════════════════════════════
#  PIXEL BORDER HELPER
# ══════════════════════════════════════════════════════════════════
def px_frame(parent, color=C["teal"], bg=C["bg_mid"], bd=3, **kw):
    f = tk.Frame(parent, bg=color, padx=bd, pady=bd, **kw)
    inner = tk.Frame(f, bg=bg)
    inner.pack(fill="both", expand=True)
    return f, inner

# ══════════════════════════════════════════════════════════════════
#  PIXEL BUTTON
# ══════════════════════════════════════════════════════════════════
class PixelBtn(tk.Button):
    def __init__(self, master, text, cmd, bg=C["btn_num"], fg=C["text"],
                 font_size=13, width=None, **kw):
        super().__init__(
            master, text=text, command=cmd,
            bg=bg, fg=fg, activebackground=C["gold_dark"], activeforeground=C["black"],
            font=pf(font_size, bold=True),
            relief="flat", bd=0, cursor="hand2",
            padx=6, pady=6,
            **({} if width is None else {"width": width}),
            **kw
        )
        self._bg = bg
        self.bind("<Enter>", lambda e: self.config(bg=self._lighten(bg)))
        self.bind("<Leave>", lambda e: self.config(bg=bg))

    def _lighten(self, hex_color):
        r = min(255, int(hex_color[1:3], 16) + 30)
        g = min(255, int(hex_color[3:5], 16) + 30)
        b = min(255, int(hex_color[5:7], 16) + 30)
        return f"#{r:02x}{g:02x}{b:02x}"

# ══════════════════════════════════════════════════════════════════
#  LABEL INPUT ROW
# ══════════════════════════════════════════════════════════════════
def input_row(parent, label_text, var=None, placeholder=""):
    row = tk.Frame(parent, bg=C["bg_mid"])
    row.pack(fill="x", padx=10, pady=4)
    tk.Label(row, text=label_text, bg=C["bg_mid"], fg=C["sand"],
             font=pf(11, bold=True), width=14, anchor="e").pack(side="left")
    frame, inner = px_frame(row, color=C["teal_dark"], bg=C["bg_card"], bd=2)
    frame.pack(side="left", fill="x", expand=True, padx=(6, 0))
    entry = tk.Entry(inner, textvariable=var, bg=C["bg_card"], fg=C["white"],
                     insertbackground=C["teal"], font=pf(11),
                     relief="flat", bd=0)
    entry.pack(fill="x", padx=6, pady=4)
    if placeholder and var is None:
        entry.insert(0, placeholder)
        entry.bind("<FocusIn>",  lambda e: entry.delete(0, "end") if entry.get() == placeholder else None)
        entry.bind("<FocusOut>", lambda e: entry.insert(0, placeholder) if entry.get() == "" else None)
    return entry

# ══════════════════════════════════════════════════════════════════
#  OUTPUT BOX
# ══════════════════════════════════════════════════════════════════
def output_box(parent, height=14):
    frame, inner = px_frame(parent, color=C["teal"], bg=C["output_bg"], bd=2)
    frame.pack(fill="both", expand=True, padx=10, pady=(6, 0))
    sb = tk.Scrollbar(inner, bg=C["bg_card"], troughcolor=C["bg_dark"])
    sb.pack(side="right", fill="y")
    txt = tk.Text(inner, bg=C["output_bg"], fg=C["output_fg"],
                  font=("Courier", 10), relief="flat", bd=0,
                  height=height, wrap="none",
                  yscrollcommand=sb.set, state="disabled",
                  selectbackground=C["teal_dark"])
    txt.pack(fill="both", expand=True, padx=4, pady=4)
    sb.config(command=txt.yview)
    xsb = tk.Scrollbar(inner, orient="horizontal", bg=C["bg_card"])
    xsb.pack(side="bottom", fill="x")
    txt.config(xscrollcommand=xsb.set)
    xsb.config(command=txt.xview)
    return txt

def set_output(txt, content):
    txt.config(state="normal")
    txt.delete("1.0", "end")
    txt.insert("end", content)
    txt.config(state="disabled")

# ══════════════════════════════════════════════════════════════════
#  SECTION TITLE
# ══════════════════════════════════════════════════════════════════
def section_title(parent, text, color=C["teal"]):
    bar = tk.Frame(parent, bg=color, height=2)
    bar.pack(fill="x", padx=10, pady=(10, 2))
    tk.Label(parent, text=f"  {text}  ", bg=C["bg_mid"], fg=color,
             font=pf(12, bold=True)).pack(pady=(0, 6))

# ══════════════════════════════════════════════════════════════════
#  MAIN APPLICATION
# ══════════════════════════════════════════════════════════════════
class NumericalCalcApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Numerical Calculator")
        self.configure(bg=C["bg_dark"])
        self.resizable(True, True)
        self.geometry("820x700")
        self.minsize(780, 640)

        # Basic calc state
        self._cur = "0"
        self._stored = 0.0
        self._op = ""
        self._fresh = True
        self._expr_str = ""

        self._build_start_screen()

    # ──────────────────────────────────────────────────────────────
    #  START SCREEN
    # ──────────────────────────────────────────────────────────────
    def _build_start_screen(self):
        self.start_frame = tk.Frame(self, bg=C["bg_dark"])
        self.start_frame.place(relwidth=1, relheight=1)

        # ── pixel scanline overlay effect (alternating dark rows) ──
        canvas = tk.Canvas(self.start_frame, bg=C["bg_dark"], highlightthickness=0)
        canvas.place(relwidth=1, relheight=1)
        self._draw_start_bg(canvas)

        # ── Content container ──
        content = tk.Frame(self.start_frame, bg=C["bg_dark"])
        content.place(relx=0.5, rely=0.5, anchor="center")

        # ── PIXEL STARS top decoration ──
        tk.Label(content, text="✦  ·  ✦  ·  ✦  ·  ✦  ·  ✦",
                 bg=C["bg_dark"], fg=C["teal"],
                 font=pf(10)).pack(pady=(0, 6))

        # ── APP TITLE ──
        title_frame, title_inner = px_frame(content, color=C["gold"], bg=C["bg_card"], bd=4)
        title_frame.pack(pady=(0, 4), padx=20, fill="x")
        tk.Label(title_inner, text="NUMERICAL",
                 bg=C["bg_card"], fg=C["gold"],
                 font=pf(26, bold=True)).pack(pady=(10, 0))
        tk.Label(title_inner, text="CALCULATOR",
                 bg=C["bg_card"], fg=C["sand"],
                 font=pf(22, bold=True)).pack(pady=(0, 10))

        # ── subtitle ──
        tk.Label(content,
                 text="Basic Arithmetic  ·  Taylor Series  ·  Bisection  ·  Newton-Raphson",
                 bg=C["bg_dark"], fg=C["muted"], font=pf(9)).pack(pady=(2, 14))

        # ── PIXEL CHARACTER (ASCII art) ──
        char_frame, char_inner = px_frame(content, color=C["teal_dark"], bg=C["bg_mid"], bd=2)
        char_frame.pack(pady=(0, 14))
        char_lines = [
            "  ▄████▄  ",
            " ████████ ",
            " ▀██████▀ ",
            "  ▄████▄  ",
            " ██ ██ ██ ",
            "  ██  ██  ",
        ]
        for line in char_lines:
            tk.Label(char_inner, text=line, bg=C["bg_mid"], fg=C["sand"],
                     font=("Courier", 11, "bold")).pack()

        # ── GROUP INFO BOX ──
        group_frame, group_inner = px_frame(content, color=C["teal"], bg=C["bg_card"], bd=3)
        group_frame.pack(pady=(0, 16), padx=20, fill="x")

        tk.Label(group_inner, text="▸ GROUP 1",
                 bg=C["bg_card"], fg=C["teal"],
                 font=pf(11, bold=True)).pack(pady=(8, 2))

        members = [
            "Jay Han Louie's Villaflor",
            "Queenie Kaye Villaflor",
            "Sonnygreg Del Parto",
        ]
        for m in members:
            tk.Label(group_inner, text=f"  ◆  {m}",
                     bg=C["bg_card"], fg=C["text"],
                     font=pf(10)).pack(anchor="w", padx=16)
        tk.Label(group_inner, text="", bg=C["bg_card"]).pack(pady=4)

        # ── BLINKING START BUTTON ──
        btn_frame = tk.Frame(content, bg=C["bg_dark"])
        btn_frame.pack(pady=(0, 10))

        start_outer, start_inner = px_frame(btn_frame, color=C["gold_dark"], bg=C["gold"], bd=4)
        start_outer.pack()
        self._start_btn = tk.Label(
            start_inner, text="  ▶  START  ",
            bg=C["gold"], fg=C["black"],
            font=pf(18, bold=True), cursor="hand2", padx=20, pady=8
        )
        self._start_btn.pack()
        self._start_btn.bind("<Button-1>", lambda e: self._launch_calc())
        self._start_btn.bind("<Enter>", lambda e: self._start_btn.config(bg=C["gold_dark"], fg=C["white"]))
        self._start_btn.bind("<Leave>", lambda e: self._start_btn.config(bg=C["gold"], fg=C["black"]))
        start_outer.bind("<Button-1>", lambda e: self._launch_calc())

        self._blink(True)

        # ── bottom stars ──
        tk.Label(content, text="✦  ·  ✦  ·  ✦  ·  ✦  ·  ✦",
                 bg=C["bg_dark"], fg=C["teal"],
                 font=pf(10)).pack(pady=(4, 0))

    def _draw_start_bg(self, canvas):
        """Draw pixel-art style dark background with grid dots."""
        self.update_idletasks()
        w = self.winfo_width() or 820
        h = self.winfo_height() or 700
        canvas.config(width=w, height=h)
        # dot grid
        for x in range(0, w, 24):
            for y in range(0, h, 24):
                canvas.create_rectangle(x, y, x+1, y+1, fill=C["teal_dark"], outline="")
        # corner decorations
        for corner in [(0,0,60,60), (w-60,0,w,60), (0,h-60,60,h), (w-60,h-60,w,h)]:
            canvas.create_rectangle(*corner, fill="", outline=C["teal"], width=2)

    def _blink(self, state):
        if not hasattr(self, '_start_btn'):
            return
        try:
            self._start_btn.config(fg=C["black"] if state else C["gold_dark"])
            self.after(600, lambda: self._blink(not state))
        except Exception:
            pass

    # ──────────────────────────────────────────────────────────────
    #  LAUNCH CALCULATOR
    # ──────────────────────────────────────────────────────────────
    def _launch_calc(self):
        self.start_frame.destroy()
        self._build_calculator()

    # ──────────────────────────────────────────────────────────────
    #  CALCULATOR SHELL
    # ──────────────────────────────────────────────────────────────
    def _build_calculator(self):
        self.configure(bg=C["bg_dark"])

        # Top bar
        top = tk.Frame(self, bg=C["bg_mid"], pady=8)
        top.pack(fill="x")
        tk.Label(top, text="◈ NUMERICAL CALCULATOR",
                 bg=C["bg_mid"], fg=C["gold"], font=pf(14, bold=True)).pack(side="left", padx=16)
        tk.Label(top, text="Group 1",
                 bg=C["bg_mid"], fg=C["muted"], font=pf(10)).pack(side="right", padx=16)
        # pixel line
        tk.Frame(self, bg=C["teal"], height=2).pack(fill="x")

        # Notebook (tabs)
        style = ttk.Style(self)
        style.theme_use("default")
        style.configure("Pixel.TNotebook",
                         background=C["bg_dark"],
                         borderwidth=0, tabmargins=[2, 2, 2, 0])
        style.configure("Pixel.TNotebook.Tab",
                         background=C["bg_card"], foreground=C["muted"],
                         font=("Courier", 10, "bold"),
                         padding=[14, 6], borderwidth=0)
        style.map("Pixel.TNotebook.Tab",
                  background=[("selected", C["teal_dark"])],
                  foreground=[("selected", C["white"])])

        nb = ttk.Notebook(self, style="Pixel.TNotebook")
        nb.pack(fill="both", expand=True, padx=8, pady=8)

        nb.add(self._tab_basic(nb),    text="⊞  Basic")
        nb.add(self._tab_approx(nb),   text="≈  Approx / Error")
        nb.add(self._tab_bisect(nb),   text="⊘  Bisection")
        nb.add(self._tab_newton(nb),   text="∂  Newton-Raphson")

    # ──────────────────────────────────────────────────────────────
    #  HELPER: tab container
    # ──────────────────────────────────────────────────────────────
    def _tab(self, parent):
        f = tk.Frame(parent, bg=C["bg_mid"])
        return f

    # ══════════════════════════════════════════════════════════════
    #  TAB 1 — BASIC CALCULATOR
    # ══════════════════════════════════════════════════════════════
    def _tab_basic(self, parent):
        tab = self._tab(parent)

        # Display area
        disp_frame, disp_inner = px_frame(tab, color=C["teal"], bg=C["bg_card"], bd=3)
        disp_frame.pack(fill="x", padx=16, pady=(16, 8))

        self._basic_expr_var = tk.StringVar(value="")
        self._basic_disp_var = tk.StringVar(value="0")

        tk.Label(disp_inner, textvariable=self._basic_expr_var,
                 bg=C["bg_card"], fg=C["muted"],
                 font=pf(10), anchor="e").pack(fill="x", padx=10, pady=(6, 0))
        tk.Label(disp_inner, textvariable=self._basic_disp_var,
                 bg=C["bg_card"], fg=C["white"],
                 font=pf(30, bold=True), anchor="e").pack(fill="x", padx=10, pady=(0, 8))

        # Button grid
        grid = tk.Frame(tab, bg=C["bg_mid"])
        grid.pack(padx=16, pady=4)

        buttons = [
            [("AC", C["btn_clr"]),  ("±",  C["btn_op"]),  ("%",  C["btn_op"]),  ("÷",  C["btn_op"])],
            [("7",  C["btn_num"]),  ("8",  C["btn_num"]),  ("9",  C["btn_num"]),  ("×",  C["btn_op"])],
            [("4",  C["btn_num"]),  ("5",  C["btn_num"]),  ("6",  C["btn_num"]),  ("−",  C["btn_op"])],
            [("1",  C["btn_num"]),  ("2",  C["btn_num"]),  ("3",  C["btn_num"]),  ("+",  C["btn_op"])],
            [("0",  C["btn_num"], 2), (".",  C["btn_num"]),  ("=",  C["btn_eq"])],
        ]

        for r, row in enumerate(buttons):
            col = 0
            for item in row:
                lbl, bg = item[0], item[1]
                span = item[2] if len(item) > 2 else 1
                btn = PixelBtn(grid, lbl, lambda k=lbl: self._basic_press(k),
                               bg=bg, font_size=15, width=5)
                btn.grid(row=r, column=col, columnspan=span,
                         padx=4, pady=4, sticky="nsew", ipadx=8, ipady=8)
                col += span

        for i in range(4):
            grid.columnconfigure(i, weight=1)

        return tab

    def _basic_press(self, key):
        s = self
        if key == "AC":
            s._cur = "0"; s._stored = 0; s._op = ""; s._fresh = True; s._expr_str = ""
        elif key == "±":
            s._cur = s._cur.lstrip("-") if s._cur.startswith("-") else (s._cur if s._cur == "0" else "-" + s._cur)
        elif key == "%":
            try: s._cur = str(float(s._cur) / 100)
            except: pass
        elif key == ".":
            if "." not in s._cur: s._cur += "."; s._fresh = False
        elif key in ("+", "−", "×", "÷"):
            if s._op and not s._fresh: self._basic_apply()
            s._stored = float(s._cur); s._op = key; s._fresh = True
            s._expr_str = self._fmt(s._stored) + " " + key
        elif key == "=":
            if s._op:
                s._expr_str += " " + s._cur + " ="
                self._basic_apply(); s._op = ""
                s._expr_str = s._cur + "  ←"
        else:
            s._cur = key if s._fresh else ("" if s._cur == "0" else s._cur) + key
            s._fresh = False
        self._basic_expr_var.set(s._expr_str)
        self._basic_disp_var.set(s._cur)

    def _basic_apply(self):
        b = float(self._cur)
        op = self._op
        r = (self._stored + b if op == "+" else
             self._stored - b if op == "−" else
             self._stored * b if op == "×" else
             (float("nan") if b == 0 else self._stored / b))
        self._cur = "Error" if math.isnan(r) else self._fmt(r)
        self._fresh = True

    def _fmt(self, n):
        if not math.isfinite(n): return "Error"
        return str(int(n)) if n == int(n) else str(round(n, 10))

    # ══════════════════════════════════════════════════════════════
    #  TAB 2 — APPROX / TRUNCATION ERROR  (e^x Taylor)
    # ══════════════════════════════════════════════════════════════
    def _tab_approx(self, parent):
        tab = self._tab(parent)
        section_title(tab, "TAYLOR SERIES  —  e^x  Approximation & Truncation Error", C["teal"])

        # Formula display
        f_frame, f_inner = px_frame(tab, color=C["teal_dark"], bg=C["bg_card"], bd=2)
        f_frame.pack(fill="x", padx=10, pady=(0, 8))
        tk.Label(f_inner, text="  e^x  =  1 + x + x²/2! + x³/3! + x⁴/4! + ...",
                 bg=C["bg_card"], fg=C["sand"], font=pf(11, bold=True)).pack(anchor="w", padx=10, pady=6)
        tk.Label(f_inner, text="  Truncation Error  =  | True Value − Approximation |",
                 bg=C["bg_card"], fg=C["muted"], font=pf(10)).pack(anchor="w", padx=10, pady=(0, 6))

        self._ax = input_row(tab, "x =", placeholder="e.g.  1.5")
        self._an = input_row(tab, "Terms (n) =", placeholder="e.g.  6")

        PixelBtn(tab, "▶  CALCULATE", self._calc_approx,
                 bg=C["teal_dark"], fg=C["white"], font_size=12).pack(pady=8, padx=10, fill="x")

        self._approx_out = output_box(tab, height=13)
        return tab

    def _calc_approx(self):
        try:
            x = float(self._ax.get())
            n = int(self._an.get())
            if n < 1: raise ValueError("n must be ≥ 1")
        except Exception as e:
            set_output(self._approx_out, f"ERROR: {e}")
            return

        true_val = math.exp(x)
        approx, fact = 0.0, 1
        lines = []
        lines.append(f"  x = {x}   |   Terms = {n}\n")
        lines.append(f"  {'Term':<6}  {'Approximation':<22}  {'True Value':<20}  Truncation Error")
        lines.append("  " + "─" * 72)

        for i in range(n):
            if i > 0: fact *= i
            approx += (x ** i) / fact
            err = abs(true_val - approx)
            lines.append(f"  {i+1:<6}  {approx:<22.10f}  {true_val:<20.10f}  {err:.10e}")

        lines.append("")
        lines.append(f"  ► True value  e^{x}  =  {true_val:.12f}")
        lines.append(f"  ► Approximation      =  {approx:.12f}")
        lines.append(f"  ► Truncation Error   =  {abs(true_val - approx):.10e}")
        set_output(self._approx_out, "\n".join(lines))

    # ══════════════════════════════════════════════════════════════
    #  TAB 3 — BISECTION METHOD
    # ══════════════════════════════════════════════════════════════
    def _tab_bisect(self, parent):
        tab = self._tab(parent)
        section_title(tab, "BISECTION METHOD  —  Root Finding", C["arrow"])

        f_frame, f_inner = px_frame(tab, color=C["arrow"], bg=C["bg_card"], bd=2)
        f_frame.pack(fill="x", padx=10, pady=(0, 8))
        tk.Label(f_inner, text="  Condition: f(a)·f(b) < 0   |   (b−a) / 2ⁿ < δ",
                 bg=C["bg_card"], fg=C["sand"], font=pf(11, bold=True)).pack(anchor="w", padx=10, pady=6)
        tk.Label(f_inner, text="  Syntax: x^2, sin(x), cos(x), exp(x), log(x), sqrt(x), 2*x+1",
                 bg=C["bg_card"], fg=C["muted"], font=pf(10)).pack(anchor="w", padx=10, pady=(0, 6))

        self._bfx   = input_row(tab, "f(x) =",      placeholder="e.g.  x^3 - x - 2")
        self._ba    = input_row(tab, "a =",          placeholder="lower bound e.g.  1")
        self._bb    = input_row(tab, "b =",          placeholder="upper bound e.g.  2")
        self._biter = input_row(tab, "Iterations =", placeholder="e.g.  10")

        PixelBtn(tab, "▶  FIND ROOT  (BISECTION)", self._calc_bisect,
                 bg=C["arrow"], fg=C["black"], font_size=12).pack(pady=8, padx=10, fill="x")

        self._bisect_out = output_box(tab, height=11)
        return tab

    def _calc_bisect(self):
        try:
            expr  = self._bfx.get().strip()
            a     = float(self._ba.get())
            b     = float(self._bb.get())
            iters = int(self._biter.get())
            if not expr: raise ValueError("Enter f(x).")
            if a >= b:   raise ValueError("a must be less than b.")
            if iters < 1: raise ValueError("Iterations must be ≥ 1.")
        except Exception as e:
            set_output(self._bisect_out, f"ERROR: {e}"); return

        try:
            fa = eval_expr(expr, a)
            fb = eval_expr(expr, b)
        except ValueError as e:
            set_output(self._bisect_out, f"ERROR: {e}"); return

        if fa * fb > 0:
            set_output(self._bisect_out,
                f"ERROR: f(a) and f(b) must have OPPOSITE signs.\n"
                f"  f({a}) = {fa:.6f}\n  f({b}) = {fb:.6f}\n"
                f"  Try a different interval.")
            return

        lines = []
        lines.append(f"  f(x) = {expr}   |   a={a}  b={b}  iters={iters}\n")
        lines.append(f"  {'Iter':<6}  {'a':<14}  {'b':<14}  {'c (midpt)':<14}  {'f(a)':<14}  {'f(c)':<14}  |b-a|/2")
        lines.append("  " + "─" * 88)

        midpoints = []
        c = a
        for i in range(1, iters + 1):
            c = (a + b) / 2.0
            try:
                fc  = eval_expr(expr, c)
            except ValueError as e:
                set_output(self._bisect_out, f"ERROR: {e}"); return
            err = abs(b - a) / 2.0
            lines.append(f"  {i:<6}  {a:<14.8f}  {b:<14.8f}  {c:<14.8f}  {fa:<14.7f}  {fc:<14.7f}  {err:.7f}")
            midpoints.append(c)
            if abs(fc) < 1e-14: break
            if fa * fc < 0: b = c; fb = fc
            else:           a = c; fa = fc

        # Find first midpoint consistent to 3 decimal places for 3 consecutive iterations
        consistent_root = c
        round3 = lambda v: round(v, 3)
        for i in range(2, len(midpoints)):
            if (round3(midpoints[i]) == round3(midpoints[i-1]) ==
                    round3(midpoints[i-2])):
                consistent_root = midpoints[i]
                break

        try:
            f_root = eval_expr(expr, consistent_root)
        except: f_root = float("nan")

        lines.append("")
        lines.append(f"  ► Approximate root   ≈  {consistent_root:.10f}")
        lines.append(f"  ► f(root)            ≈  {f_root:.10f}")
        lines.append(f"  ► Iterations done     =  {len(midpoints)}")
        set_output(self._bisect_out, "\n".join(lines))

    # ══════════════════════════════════════════════════════════════
    #  TAB 4 — NEWTON-RAPHSON METHOD
    # ══════════════════════════════════════════════════════════════
    def _tab_newton(self, parent):
        tab = self._tab(parent)
        section_title(tab, "NEWTON-RAPHSON METHOD  —  Root Finding", C["green_px"])

        f_frame, f_inner = px_frame(tab, color=C["green_px"], bg=C["bg_card"], bd=2)
        f_frame.pack(fill="x", padx=10, pady=(0, 8))
        tk.Label(f_inner, text="  x(n+1)  =  xn  −  f(xn) / f'(xn)",
                 bg=C["bg_card"], fg=C["sand"], font=pf(11, bold=True)).pack(anchor="w", padx=10, pady=6)
        tk.Label(f_inner, text="  Syntax: x^2, sin(x), cos(x), exp(x), log(x), sqrt(x), 3*x^2-1",
                 bg=C["bg_card"], fg=C["muted"], font=pf(10)).pack(anchor="w", padx=10, pady=(0, 6))

        self._nfx   = input_row(tab, "f(x) =",       placeholder="e.g.  x^3 - x - 2")
        self._ndf   = input_row(tab, "f'(x) =",      placeholder="e.g.  3*x^2 - 1")
        self._nx0   = input_row(tab, "x₀ =",         placeholder="initial guess e.g.  1.5")
        self._niter = input_row(tab, "Iterations =",  placeholder="e.g.  5")

        PixelBtn(tab, "▶  FIND ROOT  (NEWTON-RAPHSON)", self._calc_newton,
                 bg=C["green_px"], fg=C["black"], font_size=12).pack(pady=8, padx=10, fill="x")

        self._newton_out = output_box(tab, height=11)
        return tab

    def _calc_newton(self):
        try:
            f     = self._nfx.get().strip()
            df    = self._ndf.get().strip()
            x     = float(self._nx0.get())
            iters = int(self._niter.get())
            if not f or not df: raise ValueError("Enter both f(x) and f'(x).")
            if iters < 1: raise ValueError("Iterations must be ≥ 1.")
        except Exception as e:
            set_output(self._newton_out, f"ERROR: {e}"); return

        lines = []
        lines.append(f"  f(x) = {f}   |   f'(x) = {df}   |   x0={x}  iters={iters}\n")
        hdr_dfx = "f'(xn)"
        lines.append(f"  {'Iter':<6}  {'xn':<16}  {'f(xn)':<16}  {hdr_dfx:<16}  {'xn+1':<16}  |xn+1 - xn|")
        lines.append("  " + "─" * 82)

        last_xnew = x
        for i in range(1, iters + 1):
            try:
                fx  = eval_expr(f, x)
                dfx = eval_expr(df, x)
            except ValueError as e:
                set_output(self._newton_out, f"ERROR: {e}"); return

            if abs(dfx) < 1e-14:
                set_output(self._newton_out,
                    f"ERROR: f'(x) ≈ 0 at x = {x:.8f}\n  Cannot divide by zero."); return

            xnew = x - fx / dfx
            err  = abs(xnew - x)
            lines.append(f"  {i:<6}  {x:<16.9f}  {fx:<16.9f}  {dfx:<16.9f}  {xnew:<16.9f}  {err:.9f}")
            last_xnew = xnew
            x = xnew

        lines.append("")
        lines.append(f"  ► Approximate root   ≈  {last_xnew:.12f}")
        lines.append(f"  ► f(root)            ≈  {last_xnew:.12f}")
        lines.append(f"  ► Iterations done     =  {iters}")
        set_output(self._newton_out, "\n".join(lines))


# ══════════════════════════════════════════════════════════════════
#  ENTRY POINT
# ══════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    app = NumericalCalcApp()
    app.mainloop()
