import time
import streamlit as st
from PIL import ImageDraw, ImageFont
from PIL import Image
from streamlit_image_coordinates import streamlit_image_coordinates

st.set_page_config(layout="wide")

PUNKTY = {
    "1": (95, 484),
    "2": (435, 159),
    "3": (535, 54),
    "4": (475, 454),
}

OBRAZ = Image.open("Mapa.cayo.jpg").convert("RGB")
OBRAZ = OBRAZ.resize((2000, round(OBRAZ.height * 2000 / OBRAZ.width)))

rysunek = ImageDraw.Draw(OBRAZ)
czcionka = ImageFont.load_default(size=24)

for numer, (px, py) in PUNKTY.items():
    rysunek.ellipse((px - 18, py - 18, px + 18, py + 18), fill="crimson")
    rysunek.text((px, py), numer, fill="white", font=czcionka, anchor="mm")

st.markdown(
    """
    <style>
    div.stButton > button {
        transition: all 0.2s;
    }
    div.stButton > button:hover {
        background-color: crimson;
        color: white;
        border-color: crimson;
        transform: scale(1.05);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

WEJSCIA = {
    "1": "Furtka",
    "2": "Mur",
    "3": "Samolot",
    "4": "Kanały",
}

SMIERCI_NA_STARCIE = {
    "Mur": "Nie masz liny, nie przejdziesz przez ten mur bez niej.",
    "Samolot": "Skaczesz bez spadochronu? Zgon.",
    "Kanały": (
        "Idziesz 10 min kanałami, ale wyjście jest zablokowane. "
        "Dusisz się w smrodzie.\nZgon."
    ),
}

def pisz(tekst):
    placeholder = st.empty()
    if tekst in st.session_state.pokazane:
        placeholder.text(tekst)
        return
    wyswietlany_tekst = ""
    for litera in tekst:
        wyswietlany_tekst += litera
        placeholder.text(wyswietlany_tekst)
        time.sleep(0.04)
    st.session_state.pokazane.append(tekst)


def intro(animuj):
    """Wprowadzenie. animuj=True -> efekt pisania, False -> od razu."""
    linie = [
        "Witaj w grze Złodziej Esencji.",
        "Jesteś przed posesją Rosyjskiego Mafiozy.",
        "Perfumy znajdują się w jego biurze na górze wieży.",
        "Aby wygrać w tej grze, musisz ukraść najlepsze perfumy na świecie.",
        "Powodzenia!",
    ]
    st.write("-----------------------------------------------------------------")
    for linia in linie:
        if animuj:
            pisz(linia)
        else:
            st.text(linia)
    st.write("-----------------------------------------------------------------")


def wybierz_wejscie(nazwa):
    if nazwa == "Furtka":
        st.session_state.etap = "Furtka"
    elif nazwa == "Ochroniarz":
        st.session_state.etap = "Ochronairz"
    else:
        st.session_state.ostatnia_wiadomosc = SMIERCI_NA_STARCIE[nazwa]
    st.rerun()


def przycisk_restartu():
    if st.button("Powrót na początek"):
        st.session_state.etap = "start"
        st.session_state.ostatnia_wiadomosc = ""
        st.session_state.pokazane = []
        st.rerun()


if "etap" not in st.session_state:
    st.session_state.etap = "start"
if "ostatnia_wiadomosc" not in st.session_state:
    st.session_state.ostatnia_wiadomosc = ""
if "pokazane" not in st.session_state:
    st.session_state.pokazane = []
if "ostatni_etap" not in st.session_state:
    st.session_state.ostatni_etap = "start"
if "ostatni_klik" not in st.session_state:
    st.session_state.ostatni_klik = None

if st.session_state.etap != st.session_state.ostatni_etap:
    st.session_state.pokazane = []
    st.session_state.ostatni_etap = st.session_state.etap


def gra():
    if st.session_state.ostatnia_wiadomosc:
        pisz(st.session_state.ostatnia_wiadomosc)
        przycisk_restartu()
        return

    if st.session_state.etap == "start":
        st.write("Jak wejdziesz?")

        for nazwa in ["Furtka", "Mur", "Samolot", "Kanały", "Ochroniarz"]:
            if st.button(nazwa):
                wybierz_wejscie(nazwa)

    elif st.session_state.etap == "Furtka":
        pisz("Ładne kulturalne wejście.")
        pisz("Gdzie idziesz dalej?")

        if st.button("Schody"):
            st.session_state.etap = "Schody"
            st.rerun()

        if st.button("Ochroniarz"):
            st.session_state.ostatnia_wiadomosc = "Ochroniarz cię nokautuje\nZgon"
            st.rerun()

        if st.button("Wspinaczka"):
            st.session_state.ostatnia_wiadomosc = (
                "Myślisz, że jesteś Jamesem Bondem?\nRośliny pękają i"
                " spadasz.\nUmierasz!"
            )
            st.rerun()

        if st.button("Winda"):
            st.session_state.ostatnia_wiadomosc = (
                "Wchodzisz do windy\nWinda jedzie\nOchroniarze słyszą"
                " ruszającą windę\nDrzwi się otwierają, stoisz twarzą w"
                " twarz z 4 ochroniarzami\nUmierasz"
            )
            st.rerun()

    elif st.session_state.etap == "Ochronairz":
        pisz("Przebierasz się za ochroniarza i wchodzisz na posesję.")
        pisz("Spotykasz ochroniarza. On: -Jak się nazywasz?")

        if st.button("Co cię to obchodzi?"):
            st.session_state.etap = "Cela"
            st.rerun()

        if st.button("Tomek"):
            st.session_state.ostatnia_wiadomosc = (
                "Ty - Tomek.\nOchroniarz się śmieje i puszcza cię wolno\n"
                "Niestety gubisz się i łapią cię kamery"
            )
            st.rerun()

        if st.button("Mrożon"):
            st.session_state.ostatnia_wiadomosc = (
                "Niestety nie potrafisz używać swoich mocy i trafiasz w siebie\n"
                "Zamrażasz się\nZgon"
            )
            st.rerun()

    elif st.session_state.etap == "Cela":
        pisz("Ochroniarz zgarnia cię do celi.")
        pisz("Generał pyta: - Co ty tutaj robisz?")

        if st.button("Mówisz prawdę"):
            st.session_state.ostatnia_wiadomosc = (
                "Nie polecam mówić prawdy. Trafiasz do lochu na zawsze.\nZgon."
            )
            st.rerun()

        if st.button("Milczysz"):
            st.session_state.etap = "Biuro"
            st.rerun()

        if st.button("Nieważne"):
            st.session_state.ostatnia_wiadomosc = (
                "Ochroniarz bije cię do śmierci\nZgon"
            )
            st.rerun()

    elif st.session_state.etap == "Schody":
        pisz("Słuszny wybór, ruch to zdrowie")
        pisz("Jesteś przy biurze")

        if st.button("Drzwi"):
            st.session_state.ostatnia_wiadomosc = (
                "Szarpiesz za klamkę i robisz hałas.\n"
                "Ochroniarze przychodzą i cię zabijają\nZgon"
            )
            st.rerun()

        if st.button("Okno"):
            st.session_state.etap = "Biuro"
            st.rerun()

    elif st.session_state.etap == "Biuro":
        pisz("Udaje ci się wejść do biura")
        pisz("Ochroniarze nic nie wiedzą")
        pisz("Gdzie szukasz fiolki?")

        if st.button("Zobacz pod łóżkiem"):
            st.session_state.ostatnia_wiadomosc = (
                "Kładziesz się na podłogę i spada na ciebie pudełko amunicji\nZgon"
            )
            st.rerun()

        if st.button("W biurku"):
            st.session_state.etap = "Ucieczka"
            st.rerun()

        if st.button("Zobacz za obrazem"):
            st.session_state.ostatnia_wiadomosc = (
                "Odsuwasz obraz\nOn spada na podłogę i robi wielki hałas\n"
                "Ochroniarze przychodzą i cię zabijają\nZgon"
            )
            st.rerun()

        if st.button("Zobacz w sejfie"):
            st.session_state.ostatnia_wiadomosc = (
                "Próbujesz zgadnąć kod, ale ochroniarze dostają wiadomość\n"
                "Przychodzą i cię zabijają\n"
                "Zgon"
            )
            st.rerun()

    elif st.session_state.etap == "Ucieczka":
        pisz("Udało ci się znaleźć fiolkę.")
        pisz("Przydałoby się teraz uciec.")

        if st.button("Ucieczka"):
            st.session_state.etap = "Ucieczken"
            st.rerun()

        przycisk_restartu()

    elif st.session_state.etap == "Ucieczken":
        pisz("Dobry wybór.")
        pisz("Jak uciekasz?")

        if st.button("Główna brama"):
            st.session_state.etap = "dwor"
            st.rerun()

        if st.button("Mur"):
            st.session_state.ostatnia_wiadomosc = (
                "Nie masz liny, nie przejdziesz przez ten mur.\nZgon"
            )
            st.rerun()

        if st.button("Okno"):
            st.session_state.ostatnia_wiadomosc = (
                "Skaczesz, ale perfumy się tłuką i szkło przebija twoje ciało"
                "\nWykrwawiasz się\nZgon"
            )
            st.rerun()

        if st.button("Samochód"):
            st.session_state.ostatnia_wiadomosc = (
                "Próbujesz otworzyć auto, ale włącza się alarm"
                "\nOchroniarze przychodzą i cię zabijają\nZgon"
            )
            st.rerun()

    elif st.session_state.etap == "dwor":
        pisz("Jesteś poza posesją.")
        pisz("Gdzie idziesz?")

        if st.button("Lewo"):
            st.session_state.etap = "skok"
            st.rerun()

        if st.button("Prawo"):
            st.session_state.ostatnia_wiadomosc = (
                "Spotykasz ochroniarzy\nZabijają cię\nZgon"
            )
            st.rerun()

    elif st.session_state.etap == "skok":
        pisz("Dobry wybór.")
        pisz("Skaczesz do wody czy idziesz brzegiem?")

        if st.button("Skaczesz"):
            st.session_state.ostatnia_wiadomosc = (
                "Udaje ci się uciec\nBrawo\nWYGRANA"
            )
            st.rerun()

        if st.button("Brzeg"):
            st.session_state.ostatnia_wiadomosc = "Ochroniarze cię łapią\nZgon"
            st.rerun()


lewa, prawa = st.columns([1, 1])

with lewa:
    klik = streamlit_image_coordinates(OBRAZ, width=600, key="mapa")

    if klik and klik != st.session_state.ostatni_klik:
        st.session_state.ostatni_klik = klik
        skala = SZEROKOSC_ORYGINALU / klik["width"]
        x, y = klik["x"] * skala, klik["y"] * skala

        na_starcie = (
            st.session_state.etap == "start"
            and not st.session_state.ostatnia_wiadomosc
        )
        if na_starcie:
            for numer, (x1, y1, x2, y2) in OBSZARY.items():
                if x1 <= x <= x2 and y1 <= y <= y2:
                    wybierz_wejscie(WEJSCIA[numer])

with prawa:
    if st.session_state.etap == "start":
        intro(animuj=True)
    elif st.session_state.ostatnia_wiadomosc:
        intro(animuj=False)

    gra()
