import streamlit as st
import random

st.set_page_config(page_title="Mantrail – Prototípus", page_icon="🐾", layout="wide")

LOCATIONS = [
    "🏪 Piac", "🌲 Erdőszél", "🚂 Vasútállomás",
    "🥐 Pékség", "🌳 Városi Park", "🌉 Öreg Híd",
    "☕ Kávézó", "⚓ Kikötő", "⛪ Templomkert"
]

ADJACENCY = {
    0: list((1, 3)),
    1: list((0, 2, 4)),
    2: list((1, 5)),
    3: list((0, 4, 6)),
    4: list((1, 3, 5, 7)),
    5: list((2, 4, 8)),
    6: list((3, 7)),
    7: list((4, 6, 8)),
    8: list((5, 7))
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

ACTION_CARDS = [
    "🦴 Jutalomfalat (extra szimatolás)",
    "👃 Mély szimat (a szomszédos mezőket is látod)",
    "🌭 Kolbászillat (a következő kutya kimarad 1 körből)",
    "🌧️ Zápor (törli az egyik felfedett nyomot)",
    "🐕‍🦺 Csapatszellem (+1 bónuszpont, ha megtaláljátok)"
]

def init_game(num_seekers=3):
    st.session_state.initialized = True
    st.session_state.turn = 1
    st.session_state.max_turns = 12
    st.session_state.phase = "TARGET_TURN"
    st.session_state.target_type = random.choice(list(TARGETS.keys()))
    st.session_state.target_pos = random.randint(0, 8)
    st.session_state.target_history = [st.session_state.target_pos]
    st.session_state.false_trails = []
    st.session_state.revealed_clues = {}
    st.session_state.winner = None
    st.session_state.log = ["🐾 A Mantrail keresés elkezdődött! A Keresett Személy elindult..."]

    dog_names = list(DOGS.keys())
    random.shuffle(dog_names)
    st.session_state.seekers = []
    for i in range(num_seekers):
        st.session_state.seekers.append({
            "name": f"Kereső {i+1}",
            "dog": dog_names[i % len(dog_names)],
            "pos": 4,
            "stunned": False,
            "hand": random.sample(ACTION_CARDS, 2),
            "points": 0
        })
    st.session_state.current_seeker = 0

if "initialized" not in st.session_state:
    init_game(3)

st.title("🐾 MANTRAIL – Kártyajáték Prototípus")

with st.sidebar:
    st.header("⚙️ Új játék indítása")
    n_seekers = st.slider("Keresők száma", 2, 4, 3)
    if st.button("🔄 Új parti indítása", use_container_width=True):
        init_game(n_seekers)
        st.rerun()

    st.divider()
    st.markdown(f"**⏳ Kör:** {st.session_state.turn} / {st.session_state.max_turns}")
    st.progress(min(st.session_state.turn / st.session_state.max_turns, 1.0))

    st.subheader("📜 Eseménynapló")
    for entry in reversed(st.session_state.log[-8:]):
        st.caption(entry)

if st.session_state.winner:
    st.success(f"🏆 JÁTÉK VÉGE! {st.session_state.winner}")
    st.write(f"**A Keresett Személy ({st.session_state.target_type}) útvonala:** " +
             " ➔ ".join([LOCATIONS[i] for i in st.session_state.target_history]))
    for s in st.session_state.seekers:
        st.write(f"- **{s['name']} ({s['dog']}):** {s['points']} pont")
    st.stop()

col_map, col_ctrl = st.columns([1.3, 1])

with col_map:
    st.subheader("🗺️ Várostérkép (Helyszínkártyák)")
    for row in range(3):
        cols = st.columns(3)
        for col in range(3):
            idx = row * 3 + col
            with cols[col]:
                here_seekers = [f"🐕 {s['name']} ({s['dog']})" for s in st.session_state.seekers if s["pos"] == idx]
                clue_text = st.session_state.revealed_clues.get(idx, "")
                target_marker = ""
                if st.session_state.phase == "TARGET_TURN" and st.session_state.target_pos == idx:
                    target_marker = "\n🕵️ **(TE VAGY ITT)**"

                box_content = f"**{LOCATIONS[idx]}**\n"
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
        st.write(f"Jelenlegi helyed: **{LOCATIONS[st.session_state.target_pos]}**")

        valid_moves = list(range(9)) if st.session_state.target_type == "Kóborló Művész" else ADJACENCY[st.session_state.target_pos]
        move_choice = st.selectbox("Hová lépsz titokban?", valid_moves, format_func=lambda x: LOCATIONS[x])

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

        if s["stunned"]:
            st.error("🌭 Kolbászillat elterelte a kutyád figyelmét! Ebből a körből kimaradsz.")
            if st.button("Tovább a következő játékosra"):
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

            dest = st.selectbox("Hová lépsz a kutyával?", possible, format_func=lambda x: LOCATIONS[x])
            card_to_play = st.selectbox("Kijátszol egy akciókártyát? (opcionális)", ["Nem játszok ki lapot"] + s["hand"])

            if st.button("👃 Lépés és Szimatolás!", use_container_width=True):
                s["pos"] = dest
                st.session_state.log.append(f"🐕 {s['name']} ({s['dog']}) ide lépett: {LOCATIONS[dest]}")

                if card_to_play != "Nem játszok ki lapot":
                    s["hand"].remove(card_to_play)
                    s["hand"].append(random.choice(ACTION_CARDS))
                    st.session_state.log.append(f"🃏 {s['name']} kijátszotta: {card_to_play}")
                    if "Kolbászillat" in card_to_play:
                        next_idx = (st.session_state.current_seeker + 1) % len(st.session_state.seekers)
                        st.session_state.seekers[next_idx]["stunned"] = True
                    elif "Zápor" in card_to_play and st.session_state.revealed_clues:
                        first_key = next(iter(st.session_state.revealed_clues))
                        del st.session_state.revealed_clues[first_key]
                    elif "Csapatszellem" in card_to_play:
                        s["points"] += 1

                if dest == st.session_state.target_pos:
                    s["points"] += 5
                    for other in st.session_state.seekers:
                        if other != s:
                            other["points"] += 2
                    st.session_state.winner = f"{s['name']} ({s['dog']}) MEGTALÁLTA a Keresett Személyt a(z) {LOCATIONS[dest]} helyszínen!"
                    st.rerun()

                if dest in st.session_state.target_history[-3:]:
                    turns_ago = len(st.session_state.target_history) - 1 - st.session_state.target_history[::-1].index(dest)
                    st.session_state.revealed_clues[dest] = f"Friss nyom ({turns_ago} körrel ezelőtt)!"
                    st.session_state.log.append(f"🔍 Nyom található itt: {LOCATIONS[dest]}!")
                elif dest in st.session_state.false_trails and s["dog"] != "Véreb":
                    st.session_state.revealed_clues[dest] = "Friss nyom (1 körrel ezelőtt)!"
                    st.session_state.log.append(f"🔍 Nyom található itt: {LOCATIONS[dest]} (vagy csak csapda?)")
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
