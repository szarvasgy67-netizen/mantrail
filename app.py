import streamlit as st
import random

st.set_page_config(page_title="Mantrail v0.2 – Prototípus", page_icon="🐾", layout="wide")

THEMES = {
    "🏙️ Városi nyüzsgés": [
        "🏪 Piac", "🌳 Városi Park", "🚂 Vasútállomás", "🥐 Pékség",
        "☕ Kávézó", "🌉 Öreg Híd", "🏛️ Múzeum", "🛍️ Bevásárlóutca",
        "⚓ Kikötő", "⛪ Templomkert", "⛲ Szökőkút", "🚌 Buszpályaudvar"
    ],
    "🌲 Erdei túraösvény": [
        "🏕️ Táborhely", "🌲 Sűrű Fenyves", "🏞️ Kilátó", "🌊 Erdei Patak",
        "🪨 Sziklahasadék", "🍄 Gombászóhely", "🦌 Vadles", "🌉 Fahíd",
        "🏚️ Elhagyott Vadászház", "🍂 Tölgyes", "🕳️ Barlangszáj", "🚗 Erdei Parkoló"
    ],
    "🎡 Vidámpark és Fesztivál": [
        "🎡 Óriáskerék", "🍿 Popcorn Árus", "🎢 Hullámvasút", "🎪 Cirkuszi Sátor",
        "🎠 Körhinta", "👻 Szellemkastély", "🍦 Fagylaltozó", "🎯 Céllövölde",
        "🎶 Nagyszínpad", "🍔 Büfésor", "🎈 Lufis Bódé", "🚪 Főbejárat"
    ]
}

ADJACENCY = {
    0: list((1, 4)),
    1: list((0, 2, 5)),
    2: list((1, 3, 6)),
    3: list((2, 7)),
    4: list((0, 5, 8)),
    5: list((1, 4, 6, 9)),
    6: list((2, 5, 7, 10)),
    7: list((3, 6, 11)),
    8: list((4, 9)),
    9: list((5, 8, 10)),
    10: list((6, 9, 11)),
    11: list((7, 10))
}

DOGS = {
    "Véreb": "Nem téveszti meg a hamis nyom (mindig valódi nyomot talál).",
    "Vizsla": "Gyors: körönként 2 mezőt is léphet.",
    "Tacskó": "Bárhonnan szimatolhat a szomszédos mezőkre is.",
    "Border Collie": "Szimatoláskor egy szomszédos mezőt is automatikusan ellenőriz."
}

TARGETS = {
    "Feledékeny Nagypapa": "Visszaléphet oda, ahol már járt, de néha elhagy egy szagmintát.",
    "Paranoiás Túlélő": "Körönként 1 hamis nyomot is letehet a régi helyére.",
    "Kóborló Művész": "Átlósan és bárhová léphet a szomszédok közül, sőt átugorhat a térképen."
}

# Kiegyensúlyozott pakli (~45% segítő, ~28% bünti/akadály, ~27% csapat/bónusz)
DECK_TEMPLATE = (
    ["👃 Mély szimat (szomszédos mezőt is ellenőriz)"] * 6 +
    ["🦴 Jutalomfalat (+1 lépés / semlegesíti a kolbászt)"] * 6 +
    ["🧭 Szélirány (elárulja, melyik sorban van a célpont)"] * 4 +
    ["🛡️ Fókusz (immunis a következő akadályra)"] * 4 +
    ["🌭 BÜNTI: Kolbászillat (következő kutya 1 körből kimarad)"] * 5 +
    ["🐈 BÜNTI: Kóbor macska (következő kutya véletlen mezőre rohan)"] * 4 +
    ["🌧️ BÜNTI: Hirtelen zápor (törli a legrégebbi nyomot)"] * 4 +
    ["🐕‍🦺 Csapatszellem (+1 pont, ha együtt vagytok a végén)"] * 6 +
    ["🎯 Jó megérzés (+2 bónuszpont, ha te találod meg)"] * 4
)

def init_game(num_seekers=3, theme_name="🏙️ Városi nyüzsgés"):
    st.session_state.initialized = True
    st.session_state.theme_name = theme_name
    st.session_state.locations = THEMES[theme_name]
    st.session_state.turn = 1
    st.session_state.max_turns = 14
    st.session_state.phase = "TARGET_TURN"
    st.session_state.target_type = random.choice(list(TARGETS.keys()))
    st.session_state.target_pos = random.randint(0, 11)
    st.session_state.target_history = [st.session_state.target_pos]
    st.session_state.false_trails = []
    st.session_state.revealed_clues = {}
    st.session_state.winner = None
    st.session_state.deck = DECK_TEMPLATE.copy()
    random.shuffle(st.session_state.deck)
    st.session_state.log = [f"🐾 Elindult a Mantrail ({theme_name})! A Keresett Személy elrejtőzött..."]

    dog_names = list(DOGS.keys())
    random.shuffle(dog_names)
    st.session_state.seekers = []
    for i in range(num_seekers):
        st.session_state.seekers.append({
            "name": f"Kereső {i+1}",
            "dog": dog_names[i % len(dog_names)],
            "pos": 5,
            "stunned": False,
            "focused": False,
            "hand": [st.session_state.deck.pop() for _ in range(3)],
            "points": 0
        })
    st.session_state.current_seeker = 0

def draw_card():
    if not st.session_state.deck:
        st.session_state.deck = DECK_TEMPLATE.copy()
        random.shuffle(st.session_state.deck)
    return st.session_state.deck.pop()


if "locations" not in st.session_state:
    init_game(3, "🏙️ Városi nyüzsgés")

LOCS = st.session_state.locations


st.title("🐾 MANTRAIL v0.2 – Tematikus Térképes Prototípus")

with st.sidebar:
    st.header("⚙️ Játékbeállítások")
    selected_theme = st.selectbox("Térkép téma", list(THEMES.keys()))
    n_seekers = st.slider("Keresők száma", 2, 4, 3)
    if st.button("🔄 Új parti indítása", use_container_width=True):
        init_game(n_seekers, selected_theme)
        st.rerun()

    st.divider()
    st.markdown(f"**🗺️ Téma:** {st.session_state.theme_name}")
    st.markdown(f"**⏳ Kör:** {st.session_state.turn} / {st.session_state.max_turns}")
    st.markdown(f"**🃏 Pakliban maradt:** {len(st.session_state.deck)} lap")
    st.progress(min(st.session_state.turn / st.session_state.max_turns, 1.0))

    st.subheader("📜 Eseménynapló")
    for entry in reversed(st.session_state.log[-10:]):
        st.caption(entry)

if st.session_state.winner:
    st.success(f"🏆 JÁTÉK VÉGE! {st.session_state.winner}")
    st.write(f"**A Keresett Személy ({st.session_state.target_type}) útvonala:** " +
             " ➔ ".join([LOCS[i] for i in st.session_state.target_history]))
    for s in st.session_state.seekers:
        st.write(f"- **{s['name']} ({s['dog']}):** {s['points']} pont")
    st.stop()

col_map, col_ctrl = st.columns([1.4, 1])

with col_map:
    st.subheader(f"🗺️ Térkép: {st.session_state.theme_name} (3×4)")
    for row in range(3):
        cols = st.columns(4)
        for col in range(4):
            idx = row * 4 + col
            with cols[col]:
                here_seekers = [f"🐕 {s['name']} ({s['dog']})" for s in st.session_state.seekers if s["pos"] == idx]
                clue_text = st.session_state.revealed_clues.get(idx, "")
                target_marker = ""
                if st.session_state.phase == "TARGET_TURN" and st.session_state.target_pos == idx:
                    target_marker = "\n🕵️ **(TE VAGY ITT)**"

                box_content = f"**{LOCS[idx]}**\n"
                if clue_text:
                    box_content += f"\n🔍 *{clue_text}*"
                if here_seekers:
                    box_content += "\n" + "\n".join(here_seekers)
                if target_marker:
                    box_content += target_marker

                st.info(box_content)
with col_ctrl:
    if st.session_state.phase == "PASS_TO_TARGET":
        st.warning("🙈 Add át a képernyőt a **Keresett Személynek**! A keresők ne nézzenek ide!")
        if st.button("🕵️ Keresett Személy vagyok, mutasd a nézetemet", use_container_width=True):
            st.session_state.phase = "TARGET_TURN"
            st.rerun()

    elif st.session_state.phase == "TARGET_TURN":
        st.subheader(f"🕵️ Keresett Személy köre ({st.session_state.target_type})")
        st.caption(f"Képesség: {TARGETS[st.session_state.target_type]}")
        st.write(f"Jelenlegi helyed: **{LOCS[st.session_state.target_pos]}**")

        valid_moves = list(range(12)) if st.session_state.target_type == "Kóborló Művész" else ADJACENCY[st.session_state.target_pos]
        move_choice = st.selectbox("Hová lépsz titokban?", valid_moves, format_func=lambda x: LOCS[x])

        leave_false = False
        if st.session_state.target_type == "Paranoiás Túlélő":
            leave_false = st.checkbox("Hagyj egy hamis nyomot a régi helyeden!")

        if st.button("✅ Lépés rögzítése és képernyő elrejtése", use_container_width=True):
            if leave_false:
                st.session_state.false_trails.append(st.session_state.target_pos)
            st.session_state.target_pos = move_choice
            st.session_state.target_history.append(move_choice)
            st.session_state.log.append(f"🕵️ Kör {st.session_state.turn}: A Keresett Személy lépett.")
            st.session_state.current_seeker = 0
            st.session_state.phase = "SEEKER_TURN"
            st.rerun()

    elif st.session_state.phase == "SEEKER_TURN":
        s = st.session_state.seekers[st.session_state.current_seeker]
        st.subheader(f"🐕 {s['name']} köre – {s['dog']}")
        st.caption(f"Kutyaképesség: {DOGS[s['dog']]}")
        if s["focused"]:
            st.success("🛡️ Fókusz aktív: védve vagy a következő akadálytól!")

        if s["stunned"]:
            st.error("🌭 Kolbászillat elterelte a kutyád figyelmét! Ebből a körből kimaradsz.")
            if st.button("Tovább a következő játékosra", use_container_width=True):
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

            dest = st.selectbox("Hová lépsz a kutyával?", possible, format_func=lambda x: LOCS[x])
            card_to_play = st.selectbox("Kijátszol egy kártyát a kezedből? (3 lapod van)", ["Nem játszok ki lapot"] + s["hand"])

            if st.button("👃 Lépés és Szimatolás!", use_container_width=True):
                s["pos"] = dest
                st.session_state.log.append(f"🐕 {s['name']} ({s['dog']}) ide lépett: {LOCS[dest]}")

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
                        target_row = (st.session_state.target_pos // 4) + 1
                        st.toast(f"🧭 Szélirány: A Keresett Személy a(z) {target_row}. sorban van!", icon="🧭")
                        st.session_state.log.append(f"🧭 Szélirány: a célpont a(z) {target_row}. sorban van!")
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
                        s["points"] += 1
                    elif "Jó megérzés" in card_to_play:
                        s["points"] += 2

                # Találat ellenőrzése
                if dest == st.session_state.target_pos:
                    s["points"] += 5
                    for other in st.session_state.seekers:
                        if other != s:
                            other["points"] += 2
                    st.session_state.winner = f"{s['name']} ({s['dog']}) MEGTALÁLTA a Keresett Személyt a(z) {LOCS[dest]} helyszínen!"
                    st.rerun()

                # Nyomkeresés az aktuális mezőn
                if dest in st.session_state.target_history[-3:]:
                    turns_ago = len(st.session_state.target_history) - 1 - st.session_state.target_history[::-1].index(dest)
                    st.session_state.revealed_clues[dest] = f"Friss nyom ({turns_ago} körrel ezelőtt)!"
                    st.session_state.log.append(f"🔍 Nyom található itt: {LOCS[dest]}!")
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
