"""
Healthy Family Diet AI — Tkinter Desktop App
100% offline, no API key needed.
Requires: Python 3.8+ (tkinter built-in)
Run:      python healthy_family_diet.py
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import random
import os

# ── Theme ──────────────────────────────────────────────────────────────────────
GREEN       = "#1D9E75"
GREEN_DARK  = "#0F6E56"
GREEN_LIGHT = "#E1F5EE"
GREEN_TEXT  = "#085041"
BG          = "#F8F9FA"
CARD        = "#FFFFFF"
BORDER      = "#E0E0E0"
TEXT        = "#1A1A1A"
MUTED       = "#6B7280"
AMBER_BG    = "#FAEEDA"
AMBER_TEXT  = "#633806"
RED_BG      = "#FAECE7"
RED_TEXT    = "#4A1B0C"

FONT_BODY  = ("Segoe UI", 11)
FONT_BOLD  = ("Segoe UI", 11, "bold")
FONT_TITLE = ("Segoe UI", 16, "bold")
FONT_SUB   = ("Segoe UI", 13, "bold")
FONT_SMALL = ("Segoe UI", 9)

# ── Food database ──────────────────────────────────────────────────────────────
FOOD_CATEGORIES = {
    "Grains":     ["Rice","Wheat roti","Oats","Brown rice","Millet (bajra)","Jowar roti",
                   "Poha","Upma","Idli","Dosa","Bread","Quinoa","Maize roti","Besan chilla"],
    "Proteins":   ["Dal (lentils)","Rajma","Chana","Paneer","Eggs","Chicken","Fish",
                   "Mutton","Tofu","Soy chunks","Curd (dahi)","Milk","Peanuts","Moong dal"],
    "Vegetables": ["Spinach","Tomato","Onion","Potato","Cauliflower","Brinjal",
                   "Ladyfinger","Peas","Carrot","Capsicum","Bottle gourd","Bitter gourd",
                   "Drumstick","Fenugreek leaves","Colocasia"],
    "Fruits":     ["Banana","Apple","Papaya","Mango","Orange","Guava","Watermelon",
                   "Pomegranate","Grapes","Pineapple","Kiwi","Dates","Amla","Chikoo"],
    "Sprouts":    ["Moong sprouts","Chana sprouts","Methi sprouts","Lentil sprouts",
                   "Mixed sprouts","Rajma sprouts"],
}

# ── Meal database (veg / non-veg tagged) ──────────────────────────────────────
MEALS = {
    "breakfast": {
        "veg": [
            "Oats porridge with banana and almonds",
            "Idli with sambar and coconut chutney",
            "Poha with peas, peanuts and curry leaves",
            "Whole wheat upma with vegetables",
            "Besan chilla with mint chutney",
            "Moong dal dosa with tomato chutney",
            "Aloo paratha with curd and pickle",
            "Vermicelli upma with mixed vegetables",
            "Sabudana khichdi with peanuts",
            "Ragi porridge with jaggery and milk",
            "Vegetable daliya with curd",
            "Stuffed methi paratha with curd",
        ],
        "non-veg": [
            "Whole wheat toast with boiled eggs and tomato",
            "Egg bhurji with multigrain roti",
            "Omelette with vegetables and brown bread",
            "Egg poha with onion and green chilli",
        ],
    },
    "lunch": {
        "veg": [
            "Dal rice with spinach curry and curd",
            "Brown rice with rajma curry and cucumber raita",
            "Vegetable pulao with dal tadka and pickle",
            "Roti with palak paneer and moong dal",
            "Chole with jeera rice and onion salad",
            "Mixed veg sabzi with roti and buttermilk",
            "Sambar rice with papad and pickle",
            "Kadhi chawal with roasted vegetables",
            "Lobia curry with roti and carrot salad",
            "Methi dal with rice and stir-fried greens",
        ],
        "non-veg": [
            "Chicken curry with brown rice and salad",
            "Fish curry with rice and stir-fried greens",
            "Egg curry with roti and onion raita",
            "Mutton curry with rice and cucumber salad",
            "Prawn masala with rice and dal",
        ],
    },
    "snack": {
        "veg": [
            "Moong sprouts chaat with lemon",
            "Apple slices with peanut butter",
            "Papaya with lime juice",
            "Mixed fruit bowl with seeds",
            "Roasted chana with jaggery",
            "Chana sprouts with green chutney",
            "Dates and almonds",
            "Watermelon slices",
            "Guava with salt and chilli",
            "Boiled corn with butter and lemon",
            "Banana with a handful of walnuts",
            "Amla juice with roasted peanuts",
        ],
        "non-veg": [
            "Boiled eggs with sprouts salad",
            "Grilled chicken tikka (small portion)",
        ],
    },
    "dinner": {
        "veg": [
            "Whole wheat roti with paneer sabzi and salad",
            "Jowar roti with mixed vegetable curry",
            "Dosa with lentil soup and mint chutney",
            "Multigrain roti with lauki sabzi and dal",
            "Brown rice with dal makhani and salad",
            "Bajra roti with karela sabzi and curd",
            "Vegetable khichdi with curd and papad",
            "Stuffed capsicum with roti and dal soup",
            "Tofu stir-fry with quinoa and vegetables",
            "Rajma soup with multigrain bread",
        ],
        "non-veg": [
            "Grilled chicken with quinoa and roasted vegetables",
            "Fish tikka with roti and mint chutney",
            "Egg fried rice with vegetable soup",
            "Chicken soup with multigrain bread",
            "Baked fish with brown rice and salad",
        ],
    },
}

DAYS = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]

# ── Nutrition rules ────────────────────────────────────────────────────────────
def analyse_family(members, ticked, location, food_pref):
    suggestions = []
    ages = [int(m["age"].get() or 0) for m in members]
    has_child   = any(a < 13 for a in ages if a)
    has_teen    = any(13 <= a < 18 for a in ages if a)
    has_senior  = any(a >= 60 for a in ages if a)
    has_nonveg  = any(m["pref"].get() in ("Non-vegetarian","Mixed") for m in members)

    has_sprouts = any(f for f in ticked if "sprout" in f.lower())
    has_fruit   = any(f for f in ticked if f in FOOD_CATEGORIES["Fruits"])
    has_greens  = any(f for f in ticked if f in ("Spinach","Fenugreek leaves","Drumstick","Peas"))
    has_protein = any(f for f in ticked if f in ("Dal (lentils)","Rajma","Chana","Paneer","Eggs","Chicken","Fish","Moong dal"))
    has_oats    = "Oats" in ticked or "Brown rice" in ticked
    has_potato  = "Potato" in ticked

    if not has_sprouts:
        suggestions.append({"type":"Add sprout","food":"Moong sprouts",
            "reason":"Excellent plant protein and fibre — great for all ages"})
    if not has_fruit:
        suggestions.append({"type":"Add fruit","food":"Papaya or Guava",
            "reason":"Rich in Vitamin C and fibre; boosts immunity for the whole family"})
    if not has_greens:
        suggestions.append({"type":"Increase","food":"Leafy greens (spinach / methi)",
            "reason":"High in iron and folate, especially important for growing children and women"})
    if not has_protein:
        suggestions.append({"type":"Increase","food":"Dal or Chana",
            "reason":"Plant protein is essential for energy and muscle health at all ages"})
    if has_potato and not has_oats:
        suggestions.append({"type":"Replace","food":"Potato → Brown rice or Oats",
            "reason":"Lower glycemic index helps maintain steady energy throughout the day"})
    if has_child:
        suggestions.append({"type":"Increase","food":"Milk / Curd / Paneer",
            "reason":"Calcium and protein are critical for bone growth in children under 13"})
    if has_teen:
        suggestions.append({"type":"Increase","food":"Iron-rich foods (spinach, rajma)",
            "reason":"Teenagers need extra iron to support rapid growth and development"})
    if has_senior:
        suggestions.append({"type":"Add fruit","food":"Banana and Dates",
            "reason":"Potassium and natural sugars support heart health and energy for seniors"})
    if not has_nonveg:
        suggestions.append({"type":"Increase","food":"Rajma or Soy chunks",
            "reason":"Complete protein alternatives for vegetarian families"})

    return suggestions[:6]

def generate_plan(members, ticked, location, food_pref):
    has_nonveg = any(m["pref"].get() in ("Non-vegetarian","Mixed") for m in members)
    plan = []
    # Shuffle pools so each day is different
    b_pool  = MEALS["breakfast"]["veg"]  + (MEALS["breakfast"]["non-veg"]  if has_nonveg else [])
    l_pool  = MEALS["lunch"]["veg"]      + (MEALS["lunch"]["non-veg"]      if has_nonveg else [])
    sn_pool = MEALS["snack"]["veg"]      + (MEALS["snack"]["non-veg"]      if has_nonveg else [])
    d_pool  = MEALS["dinner"]["veg"]     + (MEALS["dinner"]["non-veg"]     if has_nonveg else [])

    random.shuffle(b_pool); random.shuffle(l_pool)
    random.shuffle(sn_pool); random.shuffle(d_pool)

    for i, day in enumerate(DAYS):
        plan.append({
            "day":       day,
            "breakfast": b_pool[i % len(b_pool)],
            "lunch":     l_pool[i % len(l_pool)],
            "snack":     sn_pool[i % len(sn_pool)],
            "dinner":    d_pool[i % len(d_pool)],
        })
    return plan

def regen_single_day(day_name, members, location):
    has_nonveg = any(m["pref"].get() in ("Non-vegetarian","Mixed") for m in members)
    def pick(slot):
        pool = MEALS[slot]["veg"] + (MEALS[slot]["non-veg"] if has_nonveg else [])
        return random.choice(pool)
    return {"day": day_name,
            "breakfast": pick("breakfast"), "lunch": pick("lunch"),
            "snack": pick("snack"),         "dinner": pick("dinner")}


# ── UI helpers ─────────────────────────────────────────────────────────────────
def styled_button(parent, text, command, primary=False, small=False):
    bg  = GREEN      if primary else CARD
    fg  = "white"    if primary else TEXT
    abg = GREEN_DARK if primary else "#E5E7EB"
    b = tk.Button(parent, text=text, command=command,
                  bg=bg, fg=fg, activebackground=abg, activeforeground=fg,
                  font=FONT_BOLD if not small else FONT_SMALL,
                  relief="flat", cursor="hand2",
                  padx=14 if not small else 8, pady=7 if not small else 4, bd=0)
    return b

def card_frame(parent, **kw):
    f = tk.Frame(parent, bg=CARD, relief="flat", bd=0, **kw)
    f.configure(highlightbackground=BORDER, highlightthickness=1)
    return f

def lbl(parent, text, font=FONT_BODY, fg=TEXT, bg=None, **kw):
    return tk.Label(parent, text=text, font=font, fg=fg,
                    bg=bg or parent["bg"], **kw)


# ── App ────────────────────────────────────────────────────────────────────────
class DietApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Healthy Family Diet AI")
        self.geometry("900x680")
        self.configure(bg=BG)
        self.resizable(True, True)
        self.minsize(700, 500)

        self.user_name   = tk.StringVar()
        self.house_count = tk.IntVar(value=2)
        self.members     = []
        self.app_lang    = tk.StringVar(value="English")
        self.food_pref   = tk.StringVar(value="Both")
        self.location    = tk.StringVar()
        self.ticked      = set()
        self.meal_plan   = []
        self.analysis    = []
        self._food_vars  = {}

        self._build_shell()
        self.show_screen("setup")

    # ── Shell ──────────────────────────────────────────────────────────────────
    def _build_shell(self):
        hdr = tk.Frame(self, bg=GREEN, pady=10)
        hdr.pack(fill="x")
        tk.Label(hdr, text="🥗  Healthy Family Diet AI", font=FONT_TITLE,
                 fg="white", bg=GREEN).pack(side="left", padx=20)

        self.step_frame = tk.Frame(self, bg=BG, pady=6)
        self.step_frame.pack(fill="x", padx=20)
        self.step_labels = []
        for s in ["Profile","Family","Settings","Foods","Analysis","Meal Plan"]:
            f = tk.Frame(self.step_frame, bg=BG); f.pack(side="left")
            dot = tk.Label(f, text="●", font=("Segoe UI",10), bg=BG, fg=BORDER)
            dot.pack(side="left")
            lb  = tk.Label(f, text=s, font=FONT_SMALL, bg=BG, fg=MUTED)
            lb.pack(side="left", padx=(2,10))
            self.step_labels.append((dot, lb))

        self.content = tk.Frame(self, bg=BG)
        self.content.pack(fill="both", expand=True, padx=24, pady=12)

    def show_screen(self, name):
        for w in self.content.winfo_children():
            w.destroy()
        ORDER = ["setup","family","settings","foods","analysis","plan"]
        idx = ORDER.index(name)
        for i,(dot,lb) in enumerate(self.step_labels):
            if i < idx:    dot.config(fg=GREEN_DARK); lb.config(fg=GREEN_DARK, font=FONT_SMALL)
            elif i == idx: dot.config(fg=GREEN);      lb.config(fg=GREEN,      font=FONT_BOLD)
            else:          dot.config(fg=BORDER);      lb.config(fg=MUTED,      font=FONT_SMALL)
        {"setup":self._s_setup,"family":self._s_family,"settings":self._s_settings,
         "foods":self._s_foods,"analysis":self._s_analysis,"plan":self._s_plan}[name]()

    # ── Screen 1 — Setup ───────────────────────────────────────────────────────
    def _s_setup(self):
        f = self.content
        lbl(f,"Welcome! Let's set up your profile",FONT_TITLE).pack(anchor="w",pady=(0,4))
        lbl(f,"Tell us about your household — no account or internet needed.",fg=MUTED).pack(anchor="w",pady=(0,20))

        c = card_frame(f); c.pack(fill="x",pady=(0,12))
        i = tk.Frame(c,bg=CARD,padx=16,pady=14); i.pack(fill="x")
        lbl(i,"Your name",FONT_BOLD,bg=CARD).pack(anchor="w",pady=(0,4))
        tk.Entry(i,textvariable=self.user_name,font=FONT_BODY,relief="flat",
                 highlightthickness=1,highlightbackground=BORDER).pack(fill="x",ipady=5)

        lbl(i,"People in household",FONT_BOLD,bg=CARD).pack(anchor="w",pady=(14,4))
        rf = tk.Frame(i,bg=CARD); rf.pack(anchor="w")
        for n in range(1,8):
            tk.Radiobutton(rf,text=str(n),variable=self.house_count,value=n,
                           bg=CARD,font=FONT_BODY,fg=TEXT,selectcolor=GREEN_LIGHT,
                           activebackground=CARD,cursor="hand2").pack(side="left",padx=4)

        styled_button(f,"Continue →",self._go_family,primary=True).pack(anchor="e",pady=16)

    def _go_family(self):
        if not self.user_name.get().strip():
            messagebox.showwarning("Name needed","Please enter your name first."); return
        n = self.house_count.get()
        while len(self.members) < n:
            self.members.append({"name":tk.StringVar(),"age":tk.StringVar(),
                                  "height":tk.StringVar(),"pref":tk.StringVar(value="Mixed")})
        self.members = self.members[:n]
        if self.members: self.members[0]["name"].set(self.user_name.get())
        self.show_screen("family")

    # ── Screen 2 — Family ─────────────────────────────────────────────────────
    def _s_family(self):
        f = self.content
        lbl(f,"Family members",FONT_TITLE).pack(anchor="w",pady=(0,4))
        lbl(f,"Fill in details for each person.",fg=MUTED).pack(anchor="w",pady=(0,10))

        outer = tk.Frame(f,bg=BG); outer.pack(fill="both",expand=True)
        canvas = tk.Canvas(outer,bg=BG,highlightthickness=0)
        sb = ttk.Scrollbar(outer,orient="vertical",command=canvas.yview)
        sf = tk.Frame(canvas,bg=BG)
        sf.bind("<Configure>",lambda e:canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0,0),window=sf,anchor="nw")
        canvas.configure(yscrollcommand=sb.set)
        canvas.pack(side="left",fill="both",expand=True); sb.pack(side="right",fill="y")

        for idx,m in enumerate(self.members):
            c = card_frame(sf); c.pack(fill="x",pady=5)
            inn = tk.Frame(c,bg=CARD,padx=16,pady=12); inn.pack(fill="x")
            lbl(inn,f"Person {idx+1}{' (you)' if idx==0 else ''}",FONT_BOLD,bg=CARD).pack(anchor="w",pady=(0,8))
            row = tk.Frame(inn,bg=CARD); row.pack(fill="x")
            for col_f_data in [("Name",m["name"],"e.g. Priya"),
                                ("Age (years)",m["age"],"e.g. 32"),
                                ("Height (cm)",m["height"],"e.g. 165")]:
                cf = tk.Frame(row,bg=CARD); cf.pack(side="left",fill="x",expand=True,padx=(0,10))
                lbl(cf,col_f_data[0],FONT_SMALL,fg=MUTED,bg=CARD).pack(anchor="w")
                e = tk.Entry(cf,textvariable=col_f_data[1],font=FONT_BODY,relief="flat",
                             highlightthickness=1,highlightbackground=BORDER)
                e.pack(fill="x",ipady=4)
            pf = tk.Frame(inn,bg=CARD); pf.pack(anchor="w",pady=(8,0))
            lbl(pf,"Diet type",FONT_SMALL,fg=MUTED,bg=CARD).pack(anchor="w")
            prf = tk.Frame(pf,bg=CARD); prf.pack(anchor="w")
            for opt in ("Vegetarian","Mixed","Non-vegetarian"):
                tk.Radiobutton(prf,text=opt,variable=m["pref"],value=opt,
                               bg=CARD,font=FONT_BODY,fg=TEXT,selectcolor=GREEN_LIGHT,
                               activebackground=CARD,cursor="hand2").pack(side="left",padx=4)

        bf = tk.Frame(f,bg=BG); bf.pack(fill="x",pady=10)
        styled_button(bf,"← Back",lambda:self.show_screen("setup")).pack(side="left")
        styled_button(bf,"Continue →",lambda:self.show_screen("settings"),primary=True).pack(side="right")

    # ── Screen 3 — Settings ───────────────────────────────────────────────────
    def _s_settings(self):
        f = self.content
        lbl(f,"App settings",FONT_TITLE).pack(anchor="w",pady=(0,4))
        lbl(f,"Customize food preferences for your region.",fg=MUTED).pack(anchor="w",pady=(0,16))

        c = card_frame(f); c.pack(fill="x",pady=(0,12))
        inn = tk.Frame(c,bg=CARD,padx=16,pady=14); inn.pack(fill="x")

        lbl(inn,"Interface language",FONT_BOLD,bg=CARD).pack(anchor="w",pady=(0,4))
        ttk.Combobox(inn,textvariable=self.app_lang,
                     values=["English","Hindi","Bengali","Tamil","Marathi","Telugu","Gujarati","Other"],
                     state="readonly",font=FONT_BODY,width=28).pack(anchor="w",pady=(0,14))

        lbl(inn,"Food preference",FONT_BOLD,bg=CARD).pack(anchor="w",pady=(0,6))
        pf = tk.Frame(inn,bg=CARD); pf.pack(anchor="w",pady=(0,14))
        for opt,desc in [("Local foods only","Traditional regional foods"),
                         ("International only","Global cuisines"),
                         ("Both","Mix of local and international")]:
            tk.Radiobutton(pf,text=f"{opt} — {desc}",variable=self.food_pref,value=opt,
                           bg=CARD,font=FONT_BODY,fg=TEXT,selectcolor=GREEN_LIGHT,
                           activebackground=CARD,cursor="hand2").pack(anchor="w",pady=2)

        lbl(inn,"Your city / location",FONT_BOLD,bg=CARD).pack(anchor="w",pady=(0,4))
        tk.Entry(inn,textvariable=self.location,font=FONT_BODY,relief="flat",
                 highlightthickness=1,highlightbackground=BORDER,width=32).pack(anchor="w",ipady=5)

        bf = tk.Frame(f,bg=BG); bf.pack(fill="x",pady=14)
        styled_button(bf,"← Back",lambda:self.show_screen("family")).pack(side="left")
        styled_button(bf,"Continue →",lambda:self.show_screen("foods"),primary=True).pack(side="right")

    # ── Screen 4 — Foods ──────────────────────────────────────────────────────
    def _s_foods(self):
        f = self.content
        lbl(f,"What does your family eat?",FONT_TITLE).pack(anchor="w",pady=(0,4))
        lbl(f,"Tick everything you eat regularly. Add custom foods if needed.",fg=MUTED).pack(anchor="w",pady=(0,8))

        top = tk.Frame(f,bg=BG); top.pack(fill="x",pady=(0,6))
        self._search_var = tk.StringVar()
        tk.Entry(top,textvariable=self._search_var,font=FONT_BODY,relief="flat",
                 highlightthickness=1,highlightbackground=BORDER,width=30).pack(side="left",ipady=5)
        self._tick_lbl = lbl(top,f"{len(self.ticked)} selected",FONT_SMALL,fg=GREEN)
        self._tick_lbl.pack(side="left",padx=14)
        self._search_var.trace_add("write",lambda *a:self._filter_foods())

        nb = ttk.Notebook(f); nb.pack(fill="both",expand=True)
        for cat,foods in FOOD_CATEGORIES.items():
            tab = tk.Frame(nb,bg=BG); nb.add(tab,text=cat)
            self._build_food_tab(tab,foods)

        cust = tk.Frame(f,bg=BG); cust.pack(fill="x",pady=6)
        self._custom_var = tk.StringVar()
        tk.Entry(cust,textvariable=self._custom_var,font=FONT_BODY,relief="flat",
                 highlightthickness=1,highlightbackground=BORDER,width=32).pack(side="left",ipady=5)
        styled_button(cust,"+ Add custom",self._add_custom).pack(side="left",padx=8)

        bf = tk.Frame(f,bg=BG); bf.pack(fill="x",pady=4)
        styled_button(bf,"← Back",lambda:self.show_screen("settings")).pack(side="left")
        styled_button(bf,"Analyse & Plan →",self._run_analysis,primary=True).pack(side="right")

    def _build_food_tab(self,tab,foods):
        canvas = tk.Canvas(tab,bg=BG,highlightthickness=0)
        sb = ttk.Scrollbar(tab,orient="vertical",command=canvas.yview)
        sf = tk.Frame(canvas,bg=BG)
        sf.bind("<Configure>",lambda e:canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0,0),window=sf,anchor="nw")
        canvas.configure(yscrollcommand=sb.set)
        canvas.pack(side="left",fill="both",expand=True); sb.pack(side="right",fill="y")
        COLS=4
        for i,food in enumerate(foods):
            if food not in self._food_vars:
                v = tk.BooleanVar(value=food in self.ticked)
                self._food_vars[food] = v
            else:
                v = self._food_vars[food]
            r,c = divmod(i,COLS)
            tk.Checkbutton(sf,text=food,variable=v,bg=BG,font=FONT_BODY,fg=TEXT,
                           selectcolor=GREEN_LIGHT,activebackground=BG,cursor="hand2",
                           command=lambda fd=food,vr=v:self._toggle_food(fd,vr)
                           ).grid(row=r,column=c,sticky="w",padx=8,pady=3)

    def _toggle_food(self,food,var):
        if var.get(): self.ticked.add(food)
        else:         self.ticked.discard(food)
        self._tick_lbl.config(text=f"{len(self.ticked)} selected")

    def _filter_foods(self):
        q = self._search_var.get().lower()
        matches = [f for f in self._food_vars if q in f.lower()] if q else []
        self._tick_lbl.config(text=f"{len(matches)} match(es) for '{q}'" if q else f"{len(self.ticked)} selected")

    def _add_custom(self):
        name = self._custom_var.get().strip()
        if not name: return
        self.ticked.add(name)
        self._food_vars[name] = tk.BooleanVar(value=True)
        self._custom_var.set("")
        self._tick_lbl.config(text=f"{len(self.ticked)} selected")
        messagebox.showinfo("Added",f"'{name}' added to your food list.")

    # ── Screen 5 — Analysis ───────────────────────────────────────────────────
    def _run_analysis(self):
        self.show_screen("analysis")

    def _s_analysis(self):
        f = self.content
        lbl(f,"Nutrition analysis",FONT_TITLE).pack(anchor="w",pady=(0,4))
        lbl(f,"Personalized suggestions based on your family's age, height, and diet.",fg=MUTED).pack(anchor="w",pady=(0,10))

        self._af = tk.Frame(f,bg=BG); self._af.pack(fill="both",expand=True)
        self._prog = ttk.Progressbar(f,mode="indeterminate",length=400)
        self._prog.pack(anchor="w",pady=4); self._prog.start(12)
        self._stat = lbl(f,"Analysing...",FONT_BODY,fg=GREEN); self._stat.pack(anchor="w")

        self._abf = tk.Frame(f,bg=BG); self._abf.pack(fill="x",pady=8)
        styled_button(self._abf,"← Back to foods",lambda:self.show_screen("foods")).pack(side="left")

        threading.Thread(target=self._do_analysis,daemon=True).start()

    def _do_analysis(self):
        import time; time.sleep(0.6)   # tiny delay so progress bar shows
        self.analysis = analyse_family(self.members, self.ticked,
                                       self.location.get(), self.food_pref.get())
        self.after(0, self._show_analysis)

    def _show_analysis(self):
        self._prog.stop(); self._prog.pack_forget()
        self._stat.config(text=f"Analysis complete — {len(self.analysis)} suggestions")
        TYPE_COLORS = {
            "Increase":   (GREEN_LIGHT, GREEN_TEXT),
            "Add fruit":  (GREEN_LIGHT, GREEN_TEXT),
            "Add sprout": (GREEN_LIGHT, GREEN_TEXT),
            "Reduce":     (AMBER_BG,    AMBER_TEXT),
            "Replace":    (RED_BG,      RED_TEXT),
        }
        for s in self.analysis:
            c = card_frame(self._af); c.pack(fill="x",pady=4)
            inn = tk.Frame(c,bg=CARD,padx=14,pady=10); inn.pack(fill="x")
            h = tk.Frame(inn,bg=CARD); h.pack(fill="x")
            t = s.get("type","Info")
            bg_t,fg_t = TYPE_COLORS.get(t,(GREEN_LIGHT,GREEN_TEXT))
            tk.Label(h,text=f" {t} ",bg=bg_t,fg=fg_t,font=FONT_SMALL,padx=6,pady=2).pack(side="left")
            tk.Label(h,text=s.get("food",""),bg=CARD,fg=TEXT,font=FONT_BOLD,padx=8).pack(side="left")
            tk.Label(inn,text=s.get("reason",""),bg=CARD,fg=MUTED,
                     font=FONT_BODY,wraplength=700,justify="left").pack(anchor="w",pady=(4,0))
        styled_button(self._abf,"Generate 7-day meal plan →",self._run_plan,primary=True).pack(side="right")

    # ── Screen 6 — Meal Plan ──────────────────────────────────────────────────
    def _run_plan(self): self.show_screen("plan")

    def _s_plan(self):
        f = self.content
        lbl(f,"Your 7-day family meal plan",FONT_TITLE).pack(anchor="w",pady=(0,4))
        self._ps = lbl(f,"Building plan...",FONT_BODY,fg=GREEN); self._ps.pack(anchor="w")
        self._pp = ttk.Progressbar(f,mode="indeterminate",length=400)
        self._pp.pack(anchor="w",pady=4); self._pp.start(12)

        self._dnb = ttk.Notebook(f); self._dnb.pack(fill="both",expand=True,pady=8)

        bf = tk.Frame(f,bg=BG); bf.pack(fill="x")
        styled_button(bf,"← Back",lambda:self.show_screen("analysis")).pack(side="left")
        styled_button(bf,"🔄  New plan",self._regen_plan).pack(side="right",padx=8)
        styled_button(bf,"💾  Save .txt",self._save_plan,primary=True).pack(side="right")

        threading.Thread(target=self._do_plan,daemon=True).start()

    def _do_plan(self):
        import time; time.sleep(0.5)
        self.meal_plan = generate_plan(self.members, self.ticked,
                                       self.location.get(), self.food_pref.get())
        self.after(0, self._show_plan)

    def _show_plan(self):
        self._pp.stop(); self._pp.pack_forget()
        self._ps.config(text="Plan ready ✓")
        for tab in self._dnb.tabs(): self._dnb.forget(tab)
        for d in self.meal_plan:
            tab = tk.Frame(self._dnb,bg=BG,padx=8,pady=8)
            self._dnb.add(tab,text=d["day"][:3])
            self._build_day(tab,d)

    def _build_day(self,parent,data):
        day = data.get("day","")
        tk.Label(parent,text=day,font=FONT_SUB,bg=BG,fg=GREEN).pack(anchor="w",pady=(0,8))
        for emoji,key in [("🌅  Breakfast","breakfast"),("☀️  Lunch","lunch"),
                          ("🍎  Snack","snack"),("🌙  Dinner","dinner")]:
            c = card_frame(parent); c.pack(fill="x",pady=3)
            inn = tk.Frame(c,bg=CARD,padx=14,pady=10); inn.pack(fill="x")
            tk.Label(inn,text=emoji,bg=GREEN_LIGHT,fg=GREEN_TEXT,
                     font=FONT_SMALL,padx=8,pady=3).pack(anchor="w")
            tk.Label(inn,text=data.get(key,""),bg=CARD,fg=TEXT,
                     font=FONT_BODY,wraplength=700,justify="left").pack(anchor="w",pady=(5,0))
        rf = tk.Frame(parent,bg=BG); rf.pack(anchor="e",pady=4)
        styled_button(rf,f"🔄 Regenerate {day}",
                      lambda d=data:self._regen_day(d),small=True).pack()

    def _regen_plan(self):
        for tab in self._dnb.tabs(): self._dnb.forget(tab)
        self._ps.config(text="Regenerating...")
        threading.Thread(target=self._do_plan,daemon=True).start()

    def _regen_day(self,day_data):
        day = day_data["day"]
        new = regen_single_day(day, self.members, self.location.get())
        for i,d in enumerate(self.meal_plan):
            if d["day"] == day: self.meal_plan[i] = new; break
        self._show_plan()

    def _save_plan(self):

        if not self.meal_plan:
            messagebox.showwarning(
                "No plan",
                "Generate the meal plan first."
            )
            return

        folder = "/home/vivek-bajpai/Desktop/vipul/vipul_python/Python_Codes/HealthNest"

        path = os.path.join(
            folder,
            "family_meal_plan.txt"
        )

        try:

            os.makedirs(
                folder,
                exist_ok=True
            )

            with open(
                path,
                "w",
                encoding="utf-8"
            ) as fh:

                fh.write("HEALTHY FAMILY MEAL PLAN\n")
                fh.write("=" * 40 + "\n")

                fh.write(
                    f"Family: {self.user_name.get()}'s household\n"
                )

                fh.write(
                    f"Location: {self.location.get() or 'India'}\n\n"
                )

                for d in self.meal_plan:

                    fh.write(
                        f"{d['day']}\n"
                    )

                    fh.write(
                        f"Breakfast : {d['breakfast']}\n"
                    )

                    fh.write(
                        f"Lunch     : {d['lunch']}\n"
                    )

                    fh.write(
                        f"Snack     : {d['snack']}\n"
                    )

                    fh.write(
                        f"Dinner    : {d['dinner']}\n"
                    )

                    fh.write(
                        "-" * 40 + "\n"
                    )

            messagebox.showinfo(
                "Saved!",
                f"Saved to:\n{path}"
            )

        except Exception as ex:

            messagebox.showerror(
                "Save failed",
                str(ex)
            )


if __name__ == "__main__":
    app = DietApp()
    app.mainloop()
