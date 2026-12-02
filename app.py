import streamlit as st
import random

st.set_page_config(page_title="Mantrail v0.4 – 8 Karakteres Prototípus", page_icon="🐾", layout="wide")

THEMES = {
    "🏙️ Városi nyüzsgés (24 helyszín)": [
        "🏪 Piac", "🌳 Városi Park", "🚂 Vasútállomás", "🥐 Pékség", "☕ Kávézó", "🌉 Öreg Híd", "🏛️ Múzeum", "🛍️ Bevásárlóutca",
        "⚓ Kikötő", "⛪ Templomkert", "⛲ Szökőkút", "🚌 Buszpályaudvar", "📚 Könyvtár", "🏥 Rendelő", "🎭 Színház", "📮 Posta",
        "🏟️ Stadion", "🍦 Fagyizó", "🚇 Metrólejáró", "🏨 Szálloda", "🏫 Iskolaudvar", "🚲 Kerékpárút", "🏢 Városháza", "🌳 Gesztenyesor"
    ],
    "🌲 Erdei túraösvény (24 helyszín)": [
        "🏕️ Táborhely", "🌲 Sűrű Fenyves", "🏞️ Kilátó", "🌊 Erdei Patak", "🪨 Sziklahasadék", "🍄 Gombászóhely", "🦌 Vadles", "🌉 Fahíd",
        "🏚️ Vadászház", "🍂 Tölgyes", "🕳️ Barlangszáj", "🚗 Erdei Parkoló", "🪵 Farakás", "🌿 Páfrányos", "💧 Forrás", "🦉 Bagolyvár",
        "🔥 Tűzrakóhely", "🪧 Útjelző Tábla", "🌾 Tisztás", "🍇 Szederbokor", "⛰️ Meredek Ösvény", "🌲 Kidőlt Fa", "🦅 Sziklaszirt", "🏡 Erdészlak"
    ],
    "🎡 Vidámpark és Fesztivál (24 helyszín)": [
        "🎡 Óriáskerék", "🍿 Popcorn Árus", "🎢 Hullámvasút", "🎪 Cirkuszi Sátor", "🎠 Körhinta", "👻 Szellemkastély", "🍦 Fagylaltozó", "🎯 Céllövölde",
        "🎶 Nagyszínpad", "🍔 Büfésor", "🎈 Lufis Bódé", "🚪 Főbejárat", "🚗 Dodzsem", "🔮 Jósnő Sátra", "💦 Vízi Csúszda", "🧸 Plüssbolt",
        "📸 Fotóautomata", "🎸 Utcazenész", "🏰 Ugrálóvár", "🥨 Pereces", "🚂 Kisvasút", "🎆 Tűzijáték Tér", "🪑 Pihenőpark", "🎟️ Jegypénztár"
    ],
    "🦁 Állatkert és Vadaspark (24 helyszín)": [
        "🦁 Oroszlánszikla", "🐘 Elefántház", "🦒 Zsiráfkifutó", "🐧 Pingvinmedence", "🐒 Majomház", "🐊 Hüllőház", "🦓 Szavanna", "🐻 Medvebarlang",
        "🦩 Flamingótó", "🦘 Kengurudomb", "🦭 Fókashow", "🦜 Madárröpde", "🐢 Teknőskert", "🐺 Farkaserdő", "🦙 Állatsimogató", "🦈 Akvárium",
        "🍦 Zoofagyizó", "🚂 Kisvonat", "🗺️ Információ", "🛍️ Ajándékbolt", "🌉 Függőhíd", "⛲ Vízesés", "🪑 Piknikrét", "🚪 Főkapu"
    ],
    "🏖️ Tengerparti Üdülőhely (24 helyszín)": [
        "🏖️ Homokos Part", "🌴 Pálmasétány", "⛵ Kikötőmóló", "🗼 Világítótorony", "🏄 Szörfkölcsönző", "🍹 Tengerparti Bár", "🍦 Fagylaltkocsi", "🐚 Kagylóöböl",
        "🏨 Luxusszálloda", "🌊 Sziklás Part", "🚤 Motorcsónak", "⛱️ Napernyős Sor", "🦀 Rákászstég", "🛍️ Bazársor", "🐬 Delfinárium", "🏊 Úszómedence",
        "🌅 Kilátóterasz", "🍔 Halsütöde", "🚲 Parti Bicikliút", "🏐 Strandröplabda", "⛺ Kemping", "🚌 Parti Megálló", "⛲ Díszkút", "🌴 Füvészkert"
    ],
    "✈️ Nemzetközi Repülőtér (24 helyszín)": [
        "🛫 1-es Beszállókapu", "🛬 Érkezési Csarnok", "🧳 Poggyászszalag", "🛂 Útlevél-ellenőrzés", "🛍️ Duty Free Bolt", "☕ Reptéri Kávézó", "🗼 Irányítótorony", "🛩️ Hangár",
        "💺 VIP Váróterem", "🍔 Gyorsétterem", "📰 Újságosstand", "🚕 Taxiállomás", "🚆 Reptéri Vasút", "🅿️ Parkolóház", "💱 Pénzváltó", "🧳 Csomagmegőrző",
        "👮 Biztonsági Kapu", "🏢 Légitársaság Pult", "🚌 Transzferbusz", "💊 Patika", "🖼️ Kilátóterasz", "🧸 Ajándéküzlet", "🚻 Várócsarnok", "🚪 Főbejárat"
    ],
    "🏰 Középkori Vár és Falu (24 helyszín)": [
        "🏰 Öregtorony", "🌉 Felvonóhíd", "⚔️ Lovagi Torna", "👑 Trónterem", "⚒️ Kovácsműhely", "🥖 Pékség", "🍺 Fogadó", "⛪ Kápolna",
        "🐴 Istálló", "🌾 Malom", "🛡️ Fegyvertár", "📜 Könyvtárterem", "🌿 Fűszerkert", "井 Városi Kút", "🎪 Piactér", "🧱 Várfal",
        "🌲 Várárok", "🍷 Borospince", "🧶 Szövőműhely", "🏹 Íjászpálya", "🚪 Várkapu", "🏡 Parasztház", "🪵 Favágótelep", "⛰️ Őrtorony"
    ],
    "❄️ Téli Síparadicsom (24 helyszín)": [
        "🚠 Felvonó Állomás", "⛷️ Kék Sípálya", "🏂 Snowboard Park", "🏔️ Hegytető", "☕ Hütte", "⛸️ Jégpálya", "🎿 Síkölcsönző", "🌲 Havas Fenyves",
        "🔥 Kandallós Bár", "🏨 Alpesi Hotel", "🛷 Szánkópálya", "🚑 Mentőállomás", "🌭 Forraltboros", "❄️ Jégbarlang", "📸 Panorámapont", "🚌 Síbusz Megálló",
        "🧖 Wellness Központ", "🛍️ Sportbolt", "🌉 Hegyi Híd", "🦌 Rénszarvasfarm", "🏡 Faházfalu", "🌨️ Lavinafal", "🅿️ Völgyparkoló", "🎪 Téli Fesztivál"
    ]
}


def get_adjacency_24():
    adj = {}
    for r in range(3):
        for c in range(8):
            idx = r * 8 + c
            neighbors = []
            if r > 0: neighbors.append((r - 1) * 8 + c)
            if r < 2: neighbors.append((r + 1) * 8 + c)
            if c > 0: neighbors.append(r * 8 + (c - 1))
            if c < 7: neighbors.append(r * 8 + (c + 1))
            adj[idx] = neighbors
    return adj

ADJACENCY = get_adjacency_24()

DOGS = {
    "Véreb": "Nem téveszti meg a hamis nyom, és +1 szagnyommal indul!",
    "Vizsla": "Gyors: körönként 2 mezőt is léphet.",
    "Tacskó": "Bárhonnan szimatolhat a szomszédos mezőkre is.",
    "Border Collie": "Egyedül is elkaphatja a célszemélyt bekerítés nélkül (elég 2 szagnyom)."
}

TARGETS = {
    "👴 Feledékeny Nagypapa": {
        "desc": "Visszaléphet korábbi mezőire, és extra tárgyakkal keveri meg a keresőket.",
        "cards": [
            "🃏 JOKER: Villámgyors menekülés (akár 3 lépés!)",
            "🧭 NEHEZÍTÉS 1: Merre is indultam? (bármelyik korábbi meződre visszaugorhatsz)",
            "👓 NEHEZÍTÉS 2: Elhagyott holmi (extra csalitárgyat tesz le a térképre)"
        ]
    },
    "🕵️ Paranoiás Túlélő": {
        "desc": "Profi nyomeltüntető: hamis nyomokkal és szélrohammal dolgozik.",
        "cards": [
            "🃏 JOKER: Villámgyors menekülés (akár 3 lépés!)",
            "🧪 NEHEZÍTÉS 1: Hamis szagminta (félrevezető nyom a régi helyeden)",
            "💨 NEHEZÍTÉS 2: Nyomtörlés (törli az összes felfedett nyomot a térképről)"
        ]
    },
    "🎨 Kóborló Művész": {
        "desc": "Gyorsan mozoghat, az erős festékszag pedig megzavarja a kutyákat.",
        "cards": [
            "🃏 JOKER: Villámgyors menekülés (akár 3 lépés!)",
            "🎨 NEHEZÍTÉS 1: Terpentinszag (a legközelebbi kutya megszédül, 1 körből kimarad)",
            "🎭 NEHEZÍTÉS 2: Kreatív átvágás (2 mezőt léphetsz egyszerre)"
        ]
    },
    "🏃‍♂️ Hiperaktív Kocogó": {
        "desc": "Gyors tempójú célpont, aki könnyen lerázza az üldözőket.",
        "cards": [
            "🃏 JOKER: Villámgyors menekülés (akár 3 lépés!)",
            "⚡ NEHEZÍTÉS 1: Sprint (2 lépés, és a régi helyeden nem marad szagnyom)",
            "👟 NEHEZÍTÉS 2: Tömegben futás (törli az eddigi szagnyomaidat)"
        ]
    },
    "🧺 Kíváncsi Gombász": {
        "desc": "Jól ismeri a rejtekhelyeket, nehéz sarokba szorítani.",
        "cards": [
            "🃏 JOKER: Villámgyors menekülés (akár 3 lépés!)",
            "🌿 NEHEZÍTÉS 1: Sűrű bozótos (2 lépés fedezékben, nyom nélkül)",
            "🍄 NEHEZÍTÉS 2: Erdei álca (törli a felfedett nyomokat)"
        ]
    },
    "🧒 Csintalan Kisgyerek": {
        "desc": "Fürge és kiszámíthatatlan, pillanatok alatt eltűnik a sarkokon.",
        "cards": [
            "🃏 JOKER: Villámgyors menekülés (akár 3 lépés!)",
            "🎈 NEHEZÍTÉS 1: Lufipukkasztás (a legközelebbi kutya megijed és elugrik)",
            "🕳️ NEHEZÍTÉS 2: Titkos egérút (azonnal átbújhatsz a térkép bármelyik sarkába)"
        ]
    },
    "🥖 Falánk Pékinas": {
        "desc": "Finom falatokkal és illatokkal téveszti meg a keresőkutyákat.",
        "cards": [
            "🃏 JOKER: Villámgyors menekülés (akár 3 lépés!)",
            "🌭 NEHEZÍTÉS 1: Kolbászos kifli (a legközelebbi kutya megáll enni, 1 kör kimarad)",
            "🥐 NEHEZÍTÉS 2: Morzsacsapda (hamis szagnyomokat szór szét)"
        ]
    },
    "🎭 Álruhás Színész": {
        "desc": "A megtévesztés mestere: tárgyakkal cserél helyet és hasonmásokat vet be.",
        "cards": [
            "🃏 JOKER: Villámgyors menekülés (akár 3 lépés!)",
            "🧥 NEHEZÍTÉS 1: Gyors átöltözés (helyet cserélsz egy elhagyott tárggyal)",
            "🕶️ NEHEZÍTÉS 2: Hasonmás (hamis szagnyomot hagy egy véletlenszerű helyszínen)"
        ]
    }
}

DECK_TEMPLATE = (
    ["👃 Mély szimat (szomszédos mezőt is ellenőriz)"] * 8 +
    ["🦴 Jutalomfalat (+1 lépés / semlegesíti a kolbászt)"] * 8 +
    ["🧭 Szélirány (elárulja, melyik sorban és oszlopban van)"] * 6 +
    ["🛡️ Fókusz (immunis a következő akadályra)"] * 6 +
    ["🌭 BÜNTI: Kolbászillat (következő kutya 1 körből kimarad)"] * 6 +
    ["🐈 BÜNTI: Kóbor macska (következő kutya véletlen mezőre rohan)"] * 5 +
    ["🌧️ BÜNTI: Hirtelen zápor (törli a legrégebbi nyomot)"] * 5 +
    ["🐕‍🦺 Csapatszellem (+2 pont, ha egy másik kutyával szomszédos vagy)"] * 6 +
    ["🎯 Jó megérzés (+2 bónuszpont, ha te találod meg)"] * 4
)

LOST_ITEMS = ["👓 Elhagyott szemüveg", "🧣 Kockás sál", "🧤 Fél pár kesztyű", "🦯 Sétapálca"]

def init_game(num_seekers=3, theme_name="🏙️ Városi nyüzsgés (24 helyszín)"):
    st.session_state.initialized = True
    st.session_state.theme_name = theme_name
    st.session_state.locations = THEMES[theme_name]
    st.session_state.turn = 1
    st.session_state.max_turns = 18
    st.session_state.phase = "TARGET_TURN"
    st.session_state.target_type = random.choice(list(TARGETS.keys()))
    st.session_state.target_pos = random.randint(0, 23)
    st.session_state.target_history = [st.session_state.target_pos]
    st.session_state.false_trails = []
    st.session_state.target_cards = TARGETS[st.session_state.target_type]["cards"].copy()
    st.session_state.revealed_clues = {}
    st.session_state.winner = None
    st.session_state.deck = DECK_TEMPLATE.copy()
    random.shuffle(st.session_state.deck)

    item_spots = random.sample(range(24), 4)
    st.session_state.items_on_map = {item_spots[i]: LOST_ITEMS[i] for i in range(4)}

    st.session_state.log = [f"🐾 Elindult a 24 lapos Mantrail ({theme_name})! Keressétek a nyomokat és a tárgyakat!"]

    dog_names = list(DOGS.keys())
    random.shuffle(dog_names)
    st.session_state.seekers = []
    start_positions = random.sample([i for i in range(24) if i != st.session_state.target_pos], num_seekers)

    for i in range(num_seekers):
        dog = dog_names[i % len(dog_names)]
        st.session_state.seekers.append({
            "name": f"Kereső {i+1}",
            "dog": dog,
            "pos": start_positions[i % 4],
            "stunned": False,
            "focused": False,
            "clues_collected": 1 if dog == "Véreb" else 0,
            "hand": [st.session_state.deck.pop() for _ in range(3)],
            "points": 0
        })
    st.session_state.current_seeker = 0

def draw_card():
    if not st.session_state.deck:
        st.session_state.deck = DECK_TEMPLATE.copy()
        random.shuffle(st.session_state.deck)
    return st.session_state.deck.pop()
if "locations" not in st.session_state or len(st.session_state.locations) != 24 or "target_cards" not in st.session_state:
    init_game(3, "🏙️ Városi nyüzsgés (24 helyszín)")

LOCS = st.session_state.locations

st.title("🐾 MANTRAIL v0.4 – 8 Karakteres Nyomkövető Játék")

with st.sidebar:
    st.header("⚙️ Játékbeállítások")
    selected_theme = st.selectbox("Térkép téma (24 lap)", list(THEMES.keys()), key="theme_select")
    n_seekers = st.slider("Keresők száma", 2, 4, 3, key="seekers_slider")
    if st.button("🔄 Új parti indítása", key="restart_btn", use_container_width=True):
        init_game(n_seekers, selected_theme)
        st.rerun()

    st.divider()
    st.markdown(f"**⏳ Kör:** {st.session_state.turn} / {st.session_state.max_turns}")
    st.progress(min(st.session_state.turn / st.session_state.max_turns, 1.0))

    st.subheader("🐕 Kutyák állapota")
    for s in st.session_state.seekers:
        st.write(f"**{s['name']} ({s['dog']}):** 🔍 {s['clues_collected']}/2 nyom | ⭐ {s['points']} pont")

    st.divider()
    st.subheader("📜 Eseménynapló")
    for entry in reversed(st.session_state.log[-10:]):
        st.caption(entry)

if st.session_state.winner:
    st.success(f"🏆 JÁTÉK VÉGE! {st.session_state.winner}")
    st.write(f"**A Keresett Személy ({st.session_state.target_type}) útvonala:** " +
             " ➔ ".join([LOCS[i] for i in st.session_state.target_history]))
    for s in st.session_state.seekers:
        st.write(f"- **{s['name']} ({s['dog']}):** {s['points']} pont ({s['clues_collected']} szagnyom)")
    st.stop()

col_map, col_ctrl = st.columns([1.8, 1])

with col_map:
    st.markdown("""
    <style>
    @keyframes pulseBorder {
        0% { box-shadow: 0 0 0 0 rgba(255, 193, 7, 0.8); border-color: #ffc107; }
        50% { box-shadow: 0 0 12px 4px rgba(255, 193, 7, 0.9); border-color: #ffeb3b; }
        100% { box-shadow: 0 0 0 0 rgba(255, 193, 7, 0.8); border-color: #ffc107; }
    }
    .active-dog-card {
        animation: pulseBorder 1.5s infinite;
        border: 3px solid #ffc107 !important;
        background-color: rgba(255, 193, 7, 0.18) !important;
    }
    </style>
    """, unsafe_allow_html=True)

    st.subheader(f"🗺️ {st.session_state.theme_name} (3×8)")
    dog_icons = {"Véreb": "🐕‍🦺", "Vizsla": "🐕", "Tacskó": "🌭", "Border Collie": "🐺"}

    for row in range(3):
        cols = st.columns(8)
        for col in range(8):
            idx = row * 8 + col
            with cols[col]:
                here_seekers = []
                is_active_dog_here = False
                for i, s in enumerate(st.session_state.seekers):
                    if s["pos"] == idx:
                        icon = dog_icons.get(s["dog"], "🐕")
                        here_seekers.append(f"<span style='font-size:18px;'>{icon}<b>{i+1}</b></span>")
                        if st.session_state.phase == "SEEKER_TURN" and i == st.session_state.current_seeker:
                            is_active_dog_here = True

                clue_text = st.session_state.revealed_clues.get(idx, "")
                item_text = st.session_state.items_on_map.get(idx, "")
                is_target = (st.session_state.phase == "TARGET_TURN" and st.session_state.target_pos == idx)

                title = LOCS[idx]
                badges = []
                if is_target:
                    badges.append("<span style='font-size:17px;'>🕵️<b>TE</b></span>")
                if here_seekers:
                    badges.append(" ".join(here_seekers))
                if item_text:
                    badges.append(f"📦{item_text.split()[0]}")
                if clue_text and "Friss" in clue_text:
                    badges.append("🔍<b>NYOM!</b>")
                elif clue_text:
                    badges.append("✖️")

                card_class = "active-dog-card" if is_active_dog_here else ""
                border_col = "#ff4b4b" if is_target else "#555"
                bg_col = "rgba(255,75,75,0.18)" if is_target else "rgba(128,128,128,0.08)"

                st.markdown(
                    f"""<div class="{card_class}" style="border:1px solid {border_col}; 
                    border-radius:8px; padding:6px; margin-bottom:6px; min-height:86px; font-size:12px;
                    background-color:{bg_col};">
                    <b>{title}</b><br>{' '.join(badges)}</div>""",
                    unsafe_allow_html=True
                )

with col_ctrl:
    st.info("📋 **Elkapás feltétele:** Legyen legalább **2 szagnyomod**, ÉS álljon egy társad szomszédos mezőn (vagy legyen **3 szagnyomod** / Border Collie-d)!")

    if st.session_state.phase == "PASS_TO_TARGET":
        st.warning("🙈 Add át a képernyőt a **Keresett Személynek**! A keresők ne nézzenek ide!")
        if st.button("🕵️ Keresett Személy vagyok, mutasd a nézetemet", key="reveal_target_btn", use_container_width=True):
            st.session_state.phase = "TARGET_TURN"
            st.rerun()

    elif st.session_state.phase == "TARGET_TURN":
        t_info = TARGETS[st.session_state.target_type]
        st.subheader(f"🕵️ Keresett Személy: {st.session_state.target_type}")
        st.caption(f"Stílus: {t_info['desc']}")
        st.write(f"Jelenlegi helyed: **{LOCS[st.session_state.target_pos]}**")

        target_card = st.selectbox(
            f"Kártyáid ({len(st.session_state.target_cards)} db maradt – 1 Joker + 2 egyedi nehezítés):",
            ["Nem játszok ki kártyát"] + st.session_state.target_cards,
            key="target_card_sel"
        )

        max_steps = 3 if "JOKER" in target_card else (2 if ("Sprint" in target_card or "Kreatív" in target_card or "bozótos" in target_card) else 1)
        valid_moves = set(ADJACENCY[st.session_state.target_pos])
        for _ in range(max_steps - 1):
            extra = set()
            for p in valid_moves:
                extra.update(ADJACENCY[p])
            valid_moves.update(extra)

        if "Merre is indultam" in target_card:
            valid_moves.update(st.session_state.target_history)
        if "Titkos egérút" in target_card:
            valid_moves.update(list((0, 7, 16, 23)))
        if "Gyors átöltözés" in target_card and st.session_state.items_on_map:
            valid_moves.update(st.session_state.items_on_map.keys())

        valid_moves.discard(st.session_state.target_pos)
        if not valid_moves:
            valid_moves = set(ADJACENCY[st.session_state.target_pos])

        move_choice = st.selectbox(
            f"Hová lépsz titokban? (Max. {max_steps} lépés):",
            sorted(list(valid_moves)),
            format_func=lambda x: LOCS[x],
            key="target_move_sel"
        )

        if st.button("✅ Lépés rögzítése és képernyő elrejtése", key="confirm_target_btn", use_container_width=True):
            old_pos = st.session_state.target_pos
            skip_history = False

            if target_card != "Nem játszok ki kártyát":
                st.session_state.target_cards.remove(target_card)
                st.session_state.log.append(f"🕵️ A Keresett Személy bevetett egy trükköt: {target_card.split(' (')[0]}!")

                closest_s = min(
                    st.session_state.seekers,
                    key=lambda sk: abs((sk["pos"] // 8) - (old_pos // 8)) + abs((sk["pos"] % 8) - (old_pos % 8))
                )

                if "Hamis szagminta" in target_card:
                    st.session_state.false_trails.append(old_pos)
                elif "Nyomtörlés" in target_card or "Erdei álca" in target_card:
                    st.session_state.revealed_clues = {}
                elif "Elhagyott holmi" in target_card:
                    free_spots = [i for i in range(24) if i not in st.session_state.items_on_map and i != move_choice]
                    if free_spots:
                        st.session_state.items_on_map[random.choice(free_spots)] = "🧢 Csalisapka"
                elif "Terpentinszag" in target_card or "Kolbászos kifli" in target_card:
                    if closest_s["focused"]:
                        closest_s["focused"] = False
                    else:
                        closest_s["stunned"] = True
                elif "Lufipukkasztás" in target_card:
                    if closest_s["focused"]:
                        closest_s["focused"] = False
                    else:
                        closest_s["pos"] = random.choice(ADJACENCY[closest_s["pos"]])
                elif "Sprint" in target_card or "bozótos" in target_card:
                    skip_history = True
                elif "Tömegben futás" in target_card:
                    st.session_state.target_history = [move_choice]
                    skip_history = True
                elif "Morzsacsapda" in target_card:
                    st.session_state.false_trails.extend(ADJACENCY[old_pos][:2])
                elif "Hasonmás" in target_card:
                    st.session_state.false_trails.append(random.randint(0, 23))

            st.session_state.target_pos = move_choice
            if not skip_history:
                st.session_state.target_history.append(move_choice)
            st.session_state.log.append(f"🕵️ Kör {st.session_state.turn}: A Keresett Személy lépett.")
            st.session_state.current_seeker = 0
            st.session_state.phase = "SEEKER_TURN"
            st.rerun()
    elif st.session_state.phase == "SEEKER_TURN":
        s = st.session_state.seekers[st.session_state.current_seeker]
        st.subheader(f"🐕 {s['name']} köre – {s['dog']}")
        st.caption(f"Kutyaképesség: {DOGS[s['dog']]} | Nyomok: {s['clues_collected']}")

        if s["focused"]:
            st.success("🛡️ Fókusz aktív: védve vagy a következő akadálytól!")

        if s["stunned"]:
            st.error("🌭 Kolbászillat vagy akadály elterelte a kutyád figyelmét! Ebből a körből kimaradsz.")
            if st.button("Tovább a következő játékosra", key="skip_stunned_btn", use_container_width=True):
                s["stunned"] = False
                st.session_state.current_seeker += 1
                if st.session_state.current_seeker >= len(st.session_state.seekers):
                    st.session_state.turn += 1
                    if st.session_state.turn > st.session_state.max_turns:
                        st.session_state.winner = f"A Keresett Személy ({st.session_state.target_type}) elmenekült!"
                    else:
                        st.session_state.phase = "PASS_TO_TARGET"
                st.rerun()
        else:
            possible = ADJACENCY[s["pos"]] + [s["pos"]]
            if s["dog"] == "Vizsla":
                extra = []
                for p in possible:
                    extra.extend(ADJACENCY[p])
                possible = list(set(possible + extra))

            dest = st.selectbox("Hová lépsz a kutyával?", possible, format_func=lambda x: LOCS[x], key="seeker_dest_sel")
            card_to_play = st.selectbox("Kijátszol egy kártyát a kezedből? (3 lapod van)", ["Nem játszok ki lapot"] + s["hand"], key="seeker_card_sel")

            if st.button("👃 Lépés és Szimatolás!", key="sniff_action_btn", use_container_width=True):
                s["pos"] = dest
                st.session_state.log.append(f"🐕 {s['name']} ({s['dog']}) ide lépett: {LOCS[dest]}")

                if dest in st.session_state.items_on_map:
                    found_item = st.session_state.items_on_map.pop(dest)
                    s["clues_collected"] += 1
                    s["points"] += 2
                    st.session_state.log.append(f"📦 {s['name']} megtalálta: {found_item}! (+1 szagnyom, +2 pont)")

                if card_to_play != "Nem játszok ki lapot":
                    s["hand"].remove(card_to_play)
                    s["hand"].append(draw_card())
                    st.session_state.log.append(f"🃏 {s['name']} kijátszotta: {card_to_play}")

                    next_idx = (st.session_state.current_seeker + 1) % len(st.session_state.seekers)
                    next_seeker = st.session_state.seekers[next_idx]

                    if "Kolbászillat" in card_to_play:
                        if next_seeker["focused"]:
                            next_seeker["focused"] = False
                            st.session_state.log.append(f"🛡️ {next_seeker['name']} Fókusza kivédte a kolbászillatot!")
                        else:
                            next_seeker["stunned"] = True
                    elif "Kóbor macska" in card_to_play:
                        if next_seeker["focused"]:
                            next_seeker["focused"] = False
                            st.session_state.log.append(f"🛡️ {next_seeker['name']} Fókusza kivédte a macskát!")
                        else:
                            rnd_pos = random.choice(ADJACENCY[next_seeker["pos"]])
                            next_seeker["pos"] = rnd_pos
                            st.session_state.log.append(f"🐈 A macska elcsalta {next_seeker['name']} kutyáját ide: {LOCS[rnd_pos]}!")
                    elif "Fókusz" in card_to_play:
                        s["focused"] = True
                    elif "Szélirány" in card_to_play:
                        target_row = (st.session_state.target_pos // 8) + 1
                        target_col = (st.session_state.target_pos % 8) + 1
                        st.toast(f"🧭 Szélirány: {target_row}. sor, {target_col}. oszlop környéke!", icon="🧭")
                        st.session_state.log.append(f"🧭 Szélirány: a célpont a(z) {target_row}. sor, {target_col}. oszlopban van!")
                    elif "Mély szimat" in card_to_play:
                        neighbor = random.choice(ADJACENCY[dest])
                        if neighbor in st.session_state.target_history[-3:]:
                            st.session_state.revealed_clues[neighbor] = "Mély szimat: friss nyom!"
                        else:
                            st.session_state.revealed_clues[neighbor] = "Mély szimat: tiszta."
                    elif "Zápor" in card_to_play and st.session_state.revealed_clues:
                        first_key = next(iter(st.session_state.revealed_clues))
                        del st.session_state.revealed_clues[first_key]
                    elif "Csapatszellem" in card_to_play:
                        if any(other["pos"] in ADJACENCY[dest] for other in st.session_state.seekers if other != s):
                            s["points"] += 2
                            st.session_state.log.append(f"🐕‍🦺 {s['name']} csapatmunka bónuszt kapott (+2 pont)!")
                    elif "Jó megérzés" in card_to_play:
                        s["points"] += 2

                if dest == st.session_state.target_pos:
                    has_backup = any(other["pos"] in ADJACENCY[dest] for other in st.session_state.seekers if other != s)
                    can_catch = (
                        (s["clues_collected"] >= 2 and (has_backup or s["dog"] == "Border Collie"))
                        or s["clues_collected"] >= 3
                    )
                    if can_catch:
                        s["points"] += 5
                        for other in st.session_state.seekers:
                            if other != s:
                                other["points"] += 2
                        st.session_state.winner = f"{s['name']} ({s['dog']}) SIKERESEN ELKAPTA a Keresett Személyt a(z) {LOCS[dest]} helyszínen!"
                        st.rerun()
                    else:
                        s["clues_collected"] += 1
                        s["points"] += 1
                        escape_options = [p for p in ADJACENCY[dest] if p != dest]
                        st.session_state.target_pos = random.choice(escape_options)
                        st.session_state.target_history.append(st.session_state.target_pos)
                        st.warning(f"😱 Rábukkantál a célpontra a(z) {LOCS[dest]} helyszínen, DE még nincs elég nyomod/segítséged az elkapáshoz, így kicsúszott a tömegben! (+1 szagnyom)")
                        st.session_state.log.append(f"😱 {s['name']} megpillantotta a célpontot, de az kicsúszott!")

                elif dest in st.session_state.target_history[-3:]:
                    turns_ago = len(st.session_state.target_history) - 1 - st.session_state.target_history[::-1].index(dest)
                    if LOCS[dest] not in st.session_state.revealed_clues.values():
                        s["clues_collected"] += 1
                    st.session_state.revealed_clues[dest] = f"Friss nyom ({turns_ago} körrel ezelőtt)!"
                    st.session_state.log.append(f"🔍 {s['name']} friss nyomot talált itt: {LOCS[dest]}! (+1 szagnyom)")
                elif dest in st.session_state.false_trails and s["dog"] != "Véreb":
                    st.session_state.revealed_clues[dest] = "Friss nyom (1 körrel ezelőtt)!"
                    st.session_state.log.append(f"🔍 Nyom található itt: {LOCS[dest]} (vagy csapda?)")
                else:
                    st.session_state.revealed_clues[dest] = "Nincs szagnyom."

                st.session_state.current_seeker += 1
                if st.session_state.current_seeker >= len(st.session_state.seekers):
                    st.session_state.turn += 1
                    if st.session_state.turn > st.session_state.max_turns:
                        st.session_state.winner = f"Lejárt az idő! A Keresett Személy ({st.session_state.target_type}) sikeresen elrejtőzött!"
                    else:
                        st.session_state.phase = "PASS_TO_TARGET"
                st.rerun()
