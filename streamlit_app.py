import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Igor Analytics",
    page_icon="⚽",
    layout="wide"
)

st.title("⚽ Igor Analytics")
st.subheader("Opponent Analysis Dashboard")

# ==========================
# SIDEBAR
# ==========================

st.sidebar.title("Menu")

page = st.sidebar.radio(
    "Seleziona Dashboard",
    [
        "Overview",
        "Rosa",
        "KPI Squadra",
        "Shot Analysis",
        "Pass Network",
        "Cross Analysis",
        "Possesso",
        "Set Pieces",
        "Giocatori"
    ]
)

# ==========================
# MOCK DATA
# ==========================

matches = pd.DataFrame({
    "Data": ["01/05/26", "25/04/26", "19/04/26"],
    "Risultato": ["0-0", "0-3", "2-2"],
    "xG": [1.34, -0.05, 0.48]
})

players = pd.DataFrame({
    "Giocatore": [
        "Abiuso",
        "Hasa",
        "Zuelli",
        "Zanon"
    ],
    "Minuti": [
        2846,
        2412,
        3231,
        2928
    ]
})

# ==========================
# OVERVIEW
# ==========================

if page == "Overview":

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Posizione", "11")
    col2.metric("Gol Fatti", "39")
    col3.metric("Gol Subiti", "41")
    col4.metric("Modulo", "3-5-2")

    st.markdown("---")

    st.subheader("Ultime Partite")

    st.dataframe(matches, use_container_width=True)

# ==========================
# ROSA
# ==========================

elif page == "Rosa":

    st.subheader("Minutaggi Rosa")

    fig = px.bar(
        players,
        x="Giocatore",
        y="Minuti"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================
# KPI
# ==========================

elif page == "KPI Squadra":

    st.subheader("Radar KPI")

    categories = [
        "xG",
        "Goals",
        "Possesso",
        "Pressioni",
        "Cross",
        "Dribbling"
    ]

    values = [
        65,
        55,
        50,
        80,
        70,
        60
    ]

    fig = go.Figure()

    fig.add_trace(
        go.Scatterpolar(
            r=values,
            theta=categories,
            fill="toself",
            name="Squadra"
        )
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================
# SHOTS
# ==========================

elif page == "Shot Analysis":

    st.subheader("Analisi Tiri")

    shots = pd.DataFrame({
        "Zona": [
            "Area",
            "Fuori Area"
        ],
        "Tiri": [
            320,
            168
        ]
    })

    fig = px.pie(
        shots,
        names="Zona",
        values="Tiri"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================
# PASS NETWORK
# ==========================

elif page == "Pass Network":

    st.subheader("Pass Network")

    st.info(
        "Inserire qui coordinate StatsBomb "
        "per generare il network."
    )

# ==========================
# CROSS
# ==========================

elif page == "Cross Analysis":

    st.subheader("Cross Analysis")

    cross = pd.DataFrame({
        "Lato": [
            "Sinistra",
            "Destra"
        ],
        "Cross": [
            172,
            207
        ]
    })

    fig = px.bar(
        cross,
        x="Lato",
        y="Cross"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================
# POSSESSO
# ==========================

elif page == "Possesso":

    st.subheader("Possesso Palla")

    col1, col2, col3 = st.columns(3)

    col1.metric("Possessi", "110")
    col2.metric("Durata Media", "12.7s")
    col3.metric("Tempo Totale", "23.2 min")

# ==========================
# SET PIECES
# ==========================

elif page == "Set Pieces":

    st.subheader("Corner e Punizioni")

    corner = pd.DataFrame({
        "Zona": [
            "Primo Palo",
            "Secondo Palo",
            "Fuori Area"
        ],
        "Valore": [
            24,
            23,
            42
        ]
    })

    fig = px.bar(
        corner,
        x="Zona",
        y="Valore"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================
# GIOCATORI
# ==========================

elif page == "Giocatori":

    player = st.selectbox(
        "Seleziona Giocatore",
        players["Giocatore"]
    )

    st.metric(
        "Minuti Giocati",
        int(
            players[
                players["Giocatore"] == player
            ]["Minuti"].iloc[0]
        )
    )

    st.write("Radar giocatore")
    
