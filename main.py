import streamlit as st
import random
import os

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Healthy Family Diet AI",
    page_icon="🥗",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ── Theme CSS ──────────────────────────────────────────────────────────────────
st.markdown("""
<style>
  :root { --green: #1D9E75; --green-dark: #0F6E56; --green-light: #E1F5EE; }
  html, body, [class*="css"] { font-family: 'Segoe UI', sans-serif; }
  h1 { color: #1D9E75 !important; font-size: 1.6rem !important; }
  h2 { color: #1D9E75 !important; font-size: 1.2rem !important; }
  h3 { color: #0F6E56 !important; font-size: 1rem !important; }
  .stButton > button {
    background: #1D9E75 !important; color: white !important;
    border-radius: 10px !important; border: none !important;
    padding: 0.6rem 1.2rem !important; font-size: 1rem !important;
    width: 100% !important; font-weight: 600 !important;
  }
  .stButton > button:hover { background: #0F6E56 !important; }
  .stDownloadButton > button {
    background: #085041 !important; color: white !important;
    border-radius: 10px !important; border: none !important;
    padding: 0.6rem 1.2rem !important; font-size: 1rem !important;
    width: 100% !important; font-weight: 600 !important;
  }
  .card {
    background: white; border-radius: 14px;
    padding: 1rem 1.2rem; margin-bottom: 1rem;
    border: 1px solid #E0E0E0; box-shadow: 0 1px 4px rgba(0,0,0,0.06);
  }
  .pill-green {
    display:inline-block; background:#E1F5EE; color:#085041;
    border-radius:20px; padding:2px 12px; font-size:0.82rem;
    font-weight:600; margin-right:6px;
  }
  .pill-amber {
    display:inline-block; background:#FAEEDA; color:#633806;
    border-radius:20px; padding:2px 12px; font-size:0.82rem;
    font-weight:600; margin-right:6px;
  }
  .pill-red {
    display:inline-block; background:#FAECE7; color:#4A1B0C;
    border-radius:20px; padding:2px 12px; font-size:0.82rem;
    font-weight:600; margin-right:6px;
  }
  .meal-slot {
    background:#F8FDF9; border-left:4px solid #1D9E75;
    border-radius:6px; padding:0.5rem 0.8rem; margin-bottom:0.5rem;
  }
  .meal-label { font-weight:700; color:#0F6E56; font-size:0.85rem; }
  .step-bar {
    display:flex; gap:8px; align-items:center;
    padding:0.6rem 0; margin-bottom:0.5rem; flex-wrap:wrap;
  }
  .step { font-size:0.78rem; color:#9CA3AF; }
  .step.active { color:#1D9E75; font-weight:700; }
  .step.done { color:#0F6E56; }
  .divider { color:#E0E0E0; }
  @media (max-width: 600px) {
    h1 { font-size:1.3rem !important; }
    .card { padding: 0.8rem !important; }
  }
</style>
""", unsafe_allow_html=True)

# ── Food database ──────────────────────────────────────────────────────────────
FOOD_CATEGORIES = {
    "🌾 Grains":     ["Rice","Wheat roti","Oats","Brown rice","Millet (bajra)","Jowar roti",
                      "Poha","Upma","Idli","Dosa","Bread","Quinoa","Maize roti","Besan chilla"],
    "🥚 Proteins":   ["Dal (lentils)","Rajma","Chana","Paneer","Eggs","Chicken","Fish",
                      "Mutton","Tofu","Soy chunks","Curd (dahi)","Milk","Peanuts","Moong dal"],
    "🥦 Vegetables": ["Spinach","Tomato","Onion","Potato","Cauliflower","Brinjal",
                      "Ladyfinger","Peas","Carrot","Capsicum","Bottle gourd","Bitter gourd",
                      "Drumstick","Fenugreek leaves","Colocasia"],
    "🍎 Fruits":     ["Banana","Apple","Papaya","Mango","Orange","Guava","Watermelon",
                      "Pomegranate","Grapes","Pineapple","Kiwi","Dates","Amla","Chikoo"],
    "🌱 Sprouts":    ["Moong sprouts","Chana sprouts","Methi sprouts","Lentil sprouts",
                      "Mixed sprouts","Rajma sprouts"],
}

MEALS = {
    "breakfast": {
        "veg": [
            "Oats porridge with banana and almonds",
            "Idli with sambar and coconut chutney",
            "Poha with peas, peanuts and curry leaves",
            "Whole wheat upma with mixed vegetables",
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
LANGUAGES = ["English","Hindi","Bengali","Tamil","Marathi","Telugu","Gujarati","Other"]
FOOD_PREFS = ["Both (local + international)","Local foods only","International only"]

# ── Logic ──────────────────────────────────────────────────────────────────────
def analyse_family(members, ticked):
    suggestions = []
    ages = [m["age"] for m in members if m["age"] > 0]
    has_child  = any(a < 13  for a in ages)
    has_teen   = any(13 <= a < 18 for a in ages)
    has_senior = any(a >= 60 for a in ages)
    has_nonveg = any(m["diet"] in ("Non-vegetarian","Mixed") for m in members)

    all_foods = [f for cat in FOOD_CATEGORIES.values() for f in cat]
    sprouts   = [f for f in all_foods if "sprout" in f.lower()]
    fruits    = FOOD_CATEGORIES["🍎 Fruits"]
    greens    = ["Spinach","Fenugreek leaves","Drumstick","Peas"]
    proteins  = ["Dal (lentils)","Rajma","Chana","Paneer","Eggs","Chicken","Fish","Moong dal"]

    has_sprouts = bool(ticked & set(sprouts))
    has_fruit   = bool(ticked & set(fruits))
    has_greens  = bool(ticked & set(greens))
    has_protein = bool(ticked & set(proteins))
    has_potato  = "Potato" in ticked
    has_oats    = bool(ticked & {"Oats","Brown rice","Quinoa"})

    if not has_sprouts:
        suggestions.append(("Add sprout","Moong sprouts",
            "Excellent plant protein and fibre — great for all ages","green"))
    if not has_fruit:
        suggestions.append(("Add fruit","Papaya or Guava",
            "Rich in Vitamin C and fibre; boosts immunity for the whole family","green"))
    if not has_greens:
        suggestions.append(("Increase","Leafy greens (spinach / methi)",
            "High in iron and folate — important for growing children and women","green"))
    if not has_protein:
        suggestions.append(("Increase","Dal or Chana",
            "Plant protein is essential for energy and muscle health at every age","green"))
    if has_potato and not has_oats:
        suggestions.append(("Replace","Potato → Brown rice or Oats",
            "Lower glycemic index helps maintain steady energy through the day","red"))
    if has_child:
        suggestions.append(("Increase","Milk / Curd / Paneer",
            "Calcium and protein are critical for bone growth in children under 13","green"))
    if has_teen:
        suggestions.append(("Increase","Iron-rich foods (spinach, rajma)",
            "Teenagers need extra iron to support rapid growth and development","amber"))
    if has_senior:
        suggestions.append(("Add fruit","Banana and Dates",
            "Potassium and natural sugars support heart health and energy for seniors","green"))
    if not has_nonveg:
        suggestions.append(("Increase","Rajma or Soy chunks",
            "Complete protein alternatives ideal for vegetarian families","green"))
    return suggestions[:6]

def generate_plan(members):
    has_nonveg = any(m["diet"] in ("Non-vegetarian","Mixed") for m in members)
    def pool(slot):
        p = list(MEALS[slot]["veg"]) + (list(MEALS[slot]["non-veg"]) if has_nonveg else [])
        random.shuffle(p)
        return p
    b = pool("breakfast"); l = pool("lunch"); s = pool("snack"); d = pool("dinner")
    plan = []
    for i, day in enumerate(DAYS):
        plan.append({
            "day":       day,
            "breakfast": b[i % len(b)],
            "lunch":     l[i % len(l)],
            "snack":     s[i % len(s)],
            "dinner":    d[i % len(d)],
        })
    return plan

def plan_to_txt(plan, user_name, count, location):
    lines = ["HEALTHY FAMILY MEAL PLAN", "="*40,
             f"Family: {user_name}'s household ({count} people)",
             f"Location: {location or 'India'}", ""]
    for d in plan:
        lines += [f"\n{d['day'].upper()}", "-"*30,
                  f"Breakfast : {d['breakfast']}",
                  f"Lunch     : {d['lunch']}",
                  f"Snack     : {d['snack']}",
                  f"Dinner    : {d['dinner']}"]
    return "\n".join(lines)

# ── Session state init ─────────────────────────────────────────────────────────
def init_state():
    defaults = {
        "step": 1,
        "user_name": "",
        "house_count": 2,
        "members": [],
        "app_lang": "English",
        "food_pref": "Both (local + international)",
        "location": "",
        "ticked": set(),
        "analysis": [],
        "meal_plan": [],
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()
ss = st.session_state

# ── Step bar ───────────────────────────────────────────────────────────────────
STEP_NAMES = ["Profile","Family","Settings","Foods","Analysis","Meal Plan"]

def step_bar(current):
    parts = []
    for i, name in enumerate(STEP_NAMES, 1):
        cls = "active" if i == current else ("done" if i < current else "step")
        icon = "✓ " if i < current else ""
        parts.append(f'<span class="step {cls}">{icon}{name}</span>')
        if i < len(STEP_NAMES):
            parts.append('<span class="divider">›</span>')
    st.markdown(f'<div class="step-bar">{"".join(parts)}</div>', unsafe_allow_html=True)

# ── Header ─────────────────────────────────────────────────────────────────────
st.markdown("# 🥗 Healthy Family Diet AI")
st.caption("Personalized nutrition for your whole family · 100% offline")
st.divider()
step_bar(ss.step)
st.markdown("")

# ══════════════════════════════════════════════════════════════════════════════
# STEP 1 — Profile
# ══════════════════════════════════════════════════════════════════════════════
if ss.step == 1:
    st.markdown("## 👤 Your Profile")
    st.markdown("Tell us about your household to get started.")

    with st.container():
        name = st.text_input("Your name", value=ss.user_name, placeholder="e.g. Priya")
        count = st.number_input("Number of people in household", min_value=1, max_value=10,
                                value=ss.house_count, step=1)

    if st.button("Continue →", key="s1_next"):
        if not name.strip():
            st.error("Please enter your name.")
        else:
            ss.user_name   = name.strip()
            ss.house_count = int(count)
            # Init or extend members list
            while len(ss.members) < ss.house_count:
                ss.members.append({"name":"","age":0,"height":0,"diet":"Mixed"})
            ss.members = ss.members[:ss.house_count]
            if ss.members:
                ss.members[0]["name"] = ss.user_name
            ss.step = 2
            st.rerun()

# ══════════════════════════════════════════════════════════════════════════════
# STEP 2 — Family members
# ══════════════════════════════════════════════════════════════════════════════
elif ss.step == 2:
    st.markdown("## 👨‍👩‍👧 Family Members")
    st.markdown("Fill in details for each person.")

    for i in range(ss.house_count):
        m = ss.members[i]
        tag = " (you)" if i == 0 else f" — Person {i+1}"
        with st.expander(f"{'👤' if i==0 else '👥'} {m['name'] or f'Person {i+1}'}{tag}", expanded=True):
            c1, c2 = st.columns(2)
            with c1:
                m["name"]   = st.text_input("Name", value=m["name"],
                                             placeholder="Name", key=f"m_name_{i}")
                m["age"]    = st.number_input("Age (years)", min_value=0, max_value=120,
                                              value=m["age"], step=1, key=f"m_age_{i}")
            with c2:
                m["height"] = st.number_input("Height (cm)", min_value=0, max_value=250,
                                              value=m["height"], step=1, key=f"m_ht_{i}")
                m["diet"]   = st.selectbox("Diet type",
                                           ["Vegetarian","Mixed","Non-vegetarian"],
                                           index=["Vegetarian","Mixed","Non-vegetarian"].index(m["diet"]),
                                           key=f"m_diet_{i}")
        ss.members[i] = m

    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Back", key="s2_back"): ss.step = 1; st.rerun()
    with col2:
        if st.button("Continue →", key="s2_next"): ss.step = 3; st.rerun()

# ══════════════════════════════════════════════════════════════════════════════
# STEP 3 — App settings
# ══════════════════════════════════════════════════════════════════════════════
elif ss.step == 3:
    st.markdown("## ⚙️ App Settings")
    st.markdown("Customize food preferences for your region.")

    ss.app_lang  = st.selectbox("Interface language", LANGUAGES,
                                index=LANGUAGES.index(ss.app_lang))
    ss.food_pref = st.radio("Food preference", FOOD_PREFS,
                            index=FOOD_PREFS.index(ss.food_pref))
    ss.location  = st.text_input("Your city / location",
                                 value=ss.location, placeholder="e.g. Dhanbad, Jharkhand")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Back", key="s3_back"): ss.step = 2; st.rerun()
    with col2:
        if st.button("Continue →", key="s3_next"): ss.step = 4; st.rerun()

# ══════════════════════════════════════════════════════════════════════════════
# STEP 4 — Food selection
# ══════════════════════════════════════════════════════════════════════════════
elif ss.step == 4:
    st.markdown("## 🍽️ What Does Your Family Eat?")
    st.markdown("Select everything you eat regularly. Add custom foods below.")

    tabs = st.tabs(list(FOOD_CATEGORIES.keys()))
    for tab, (cat, foods) in zip(tabs, FOOD_CATEGORIES.items()):
        with tab:
            selected = st.multiselect(
                f"Select from {cat}",
                options=foods,
                default=[f for f in foods if f in ss.ticked],
                key=f"food_{cat}",
                label_visibility="collapsed",
            )
            ss.ticked = (ss.ticked - set(foods)) | set(selected)

    st.markdown("---")
    st.markdown("**Add a custom food:**")
    c1, c2 = st.columns([3,1])
    with c1:
        custom = st.text_input("Custom food name", placeholder="e.g. Sattu", key="custom_food",
                               label_visibility="collapsed")
    with c2:
        if st.button("➕ Add", key="add_custom"):
            if custom.strip():
                ss.ticked.add(custom.strip())
                st.success(f"'{custom.strip()}' added!")

    st.info(f"✅ **{len(ss.ticked)} foods selected**")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Back", key="s4_back"): ss.step = 3; st.rerun()
    with col2:
        if st.button("Analyse & Plan →", key="s4_next"): ss.step = 5; st.rerun()

# ══════════════════════════════════════════════════════════════════════════════
# STEP 5 — Nutrition analysis
# ══════════════════════════════════════════════════════════════════════════════
elif ss.step == 5:
    st.markdown("## 🔬 Nutrition Analysis")
    st.markdown("Personalized suggestions based on your family's profile and current diet.")

    if not ss.analysis:
        with st.spinner("Analysing your family's nutrition profile..."):
            ss.analysis = analyse_family(ss.members[:ss.house_count], ss.ticked)

    PILL = {"green":"pill-green","amber":"pill-amber","red":"pill-red"}
    for stype, food, reason, color in ss.analysis:
        pill_cls = PILL.get(color,"pill-green")
        st.markdown(f"""
        <div class="card">
          <span class="{pill_cls}">{stype}</span>
          <strong>{food}</strong>
          <p style="margin:0.4rem 0 0;color:#555;font-size:0.92rem">{reason}</p>
        </div>""", unsafe_allow_html=True)

    st.markdown("")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Back to foods", key="s5_back"):
            ss.analysis = []; ss.step = 4; st.rerun()
    with col2:
        if st.button("Generate 7-day meal plan →", key="s5_next"):
            ss.meal_plan = []
            ss.step = 6; st.rerun()

# ══════════════════════════════════════════════════════════════════════════════
# STEP 6 — Meal plan
# ══════════════════════════════════════════════════════════════════════════════
elif ss.step == 6:
    st.markdown("## 📅 Your 7-Day Family Meal Plan")

    if not ss.meal_plan:
        with st.spinner("Building your personalized meal plan..."):
            ss.meal_plan = generate_plan(ss.members[:ss.house_count])

    # Regenerate buttons
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Back to analysis", key="s6_back"):
            ss.step = 5; st.rerun()
    with col2:
        if st.button("🔄 Regenerate full plan", key="s6_regen"):
            ss.meal_plan = generate_plan(ss.members[:ss.house_count])
            st.rerun()

    st.markdown("")

    # Day tabs
    day_tabs = st.tabs([d["day"][:3] for d in ss.meal_plan])
    for tab, day_data in zip(day_tabs, ss.meal_plan):
        with tab:
            st.markdown(f"### {day_data['day']}")
            for emoji, slot, key in [
                ("🌅","Breakfast","breakfast"),
                ("☀️","Lunch","lunch"),
                ("🍎","Snack","snack"),
                ("🌙","Dinner","dinner"),
            ]:
                st.markdown(f"""
                <div class="meal-slot">
                  <div class="meal-label">{emoji} {slot}</div>
                  <div style="margin-top:4px;font-size:0.95rem">{day_data[key]}</div>
                </div>""", unsafe_allow_html=True)

            if st.button(f"🔄 Regenerate {day_data['day']}", key=f"regen_{day_data['day']}"):
                members = ss.members[:ss.house_count]
                has_nonveg = any(m["diet"] in ("Non-vegetarian","Mixed") for m in members)
                def pick(slot):
                    p = list(MEALS[slot]["veg"]) + (list(MEALS[slot]["non-veg"]) if has_nonveg else [])
                    return random.choice(p)
                for i, d in enumerate(ss.meal_plan):
                    if d["day"] == day_data["day"]:
                        ss.meal_plan[i] = {
                            "day": day_data["day"],
                            "breakfast": pick("breakfast"),
                            "lunch": pick("lunch"),
                            "snack": pick("snack"),
                            "dinner": pick("dinner"),
                        }
                        break
                st.rerun()

    # Download
    st.markdown("---")
    txt = plan_to_txt(ss.meal_plan, ss.user_name, ss.house_count, ss.location)
    st.download_button(
        label="💾 Download meal plan as .txt",
        data=txt,
        file_name="family_meal_plan.txt",
        mime="text/plain",
        key="download_plan",
    )

    # Summary card
    st.markdown("---")
    st.markdown("### 👨‍👩‍👧 Family Summary")
    for m in ss.members[:ss.house_count]:
        name  = m["name"] or "Person"
        age   = f"{m['age']} yrs" if m["age"] else "—"
        ht    = f"{m['height']} cm" if m["height"] else "—"
        diet  = m["diet"]
        st.markdown(f"- **{name}** · Age {age} · Height {ht} · {diet}")
