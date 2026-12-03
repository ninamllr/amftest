import streamlit as st
import plotly.graph_objects as go

st.set_page_config(page_title="ATM", layout="wide")

st.title("geheimer Test")

name = st.text_input("Dein Name")
st.subheader("Lifestyle & Vibe")

drink = st.radio(
    "Welches Getränk spricht dich am meisten an?",
    [
        "Club Mate",
        "Matcha",
        "Tee",
        "Cappuccino",
        "Filterkaffee schwarz",
        "Cola Zero"
    ]
)

sleep = st.radio(
    "Wie viel Schlaf brauchst du idealerweise?",
    [
        "5-6 Stunden",
        "7 Stunden",
        "8 Stunden",
        "9+ Stunden"
    ]
)

animal = st.radio(
    "Welches Tier beschreibt dich am ehesten?",
    [
        "Waschbär",
        "Capybara",
        "Katze"
    ]
)

home = st.radio(
    "Deine Wohnung ist eher ...",
    [
        "Kreatives Chaos",
        "Gemütlich",
        "Funktional"
    ]
)

job = st.radio(
    "Welchen Beruf würdest du spontan wählen?",
    [
        "Fotograf",
        "Barkeeper",
        "Lehrer",
        "Tierpfleger",
        "Journalist",
        "Anwalt"
    ]
)

transport = st.radio(
    "Welche Fortbewegung wählst du am liebsten?",
    [
        "Fahrrad",
        "Zu Fuß",
        "Auto"
    ]
)
style = st.radio(
    "Welcher Kleidungsstil beschreibt dich am besten?",
    [
        "Second-Hand, Stofftasche, Sneaker",
        "Bequem und gemütlich",
        "Schlicht und dunkel",
        "Outdoor-Jacke ohne Outdoor-Aktivität",
        "Business Casual"
    ]
)

music = st.radio(
    "Welche Musik läuft bei dir am ehesten?",
    [
        "Indie / Alternative",
        "Singer-Songwriter",
        "Techno",
        "Jazz / Klassik",
        "Deutschrap",
        "Alles quer durcheinander"
    ]
)

coffee = st.radio(
    "Wie trinkst du Kaffee?",
    [
        "Schwarz",
        "Cappuccino",
        "Flat White",
        "Hafermilch-Kaffee",
        "Ich trinke keinen Kaffee"
    ]
)

shopping = st.radio(
    "Im Supermarkt kaufst du spontan ...",
    [
        "Irgendetwas Neues zum Probieren",
        "Snacks für andere",
        "Genau das, wofür ich gekommen bin"
    ]
)

rain = st.radio(
    "Es regnet den ganzen Tag. Dein erster Gedanke?",
    [
        "Mal schauen, was man trotzdem erleben kann",
        "Tee und Kuscheldecke",
        "Wenigstens sind weniger Leute draußen"
    ]
)

tabs = st.radio(
    "Wie viele Browser-Tabs hast du meistens offen?",
    [
        "0-5",
        "6-15",
        "16-30",
        "31+"
    ]
)

party = st.radio(
    "Welche Person bist du auf einer Party?",
    [
        "Wer hat die Musik übernommen?",
        "Hat jeder genug zu essen?",
        "Lasst uns über etwas Kontroverses reden."
    ]
)

questions = [

("Wenn Pläne kurzfristig geändert werden, finde ich meistens einen Weg, das Beste daraus zu machen.","atzig"),
("Mir ist wichtig, dass sich alle in einer Gruppe wohlfühlen.","mausig"),
("Ich widerspreche auch dann, wenn alle anderen einer Meinung sind.","fotzig"),
("Ich probiere lieber etwas Neues aus als immer das Gleiche.","atzig"),
("Freunde erzählen mir oft persönliche Dinge.","mausig"),
("Ich sage häufig genau das, was andere sich nicht trauen zu sagen.","fotzig"),
("Ich merke oft früh, wenn schlechte Stimmung entsteht.","mausig"),
("Manchmal teste ich absichtlich die Reaktion anderer Menschen.","fotzig"),
("Mein Arbeitsplatz verändert regelmäßig seinen Ordnungszustand.","atzig"),
("Menschen kommen oft zu mir, wenn sie Hilfe brauchen.","mausig"),
("Ich diskutiere gerne über Dinge, die mich interessieren.","fotzig"),
("Mit mir wird es selten langweilig.","atzig"),
("Ich bringe Menschen gerne zusammen.","mausig"),
("Ich habe zu erstaunlich vielen Themen eine Meinung.","fotzig"),
("Interessante Geschichten sind mir oft wichtiger als perfekte Planung.","atzig"),
("Man kann sich auf mich verlassen.","mausig"),
("Spontane Wochenendtrips reizen mich.","atzig"),
("Ich kümmere mich oft darum, dass alles funktioniert.","mausig"),
("Ich kann mir einen guten Spruch selten verkneifen.","fotzig"),
("Ich komme regelmäßig auf verrückte Ideen.","atzig"),
("Ich nehme selten ein Blatt vor den Mund.","fotzig")

]

answers = []

st.subheader("Bewerte jede Aussage")

for i, (question, category) in enumerate(questions):
    score = st.slider(
        f"{i+1}. {question}",
        1,
        5,
        3,
        key=i
    )
    answers.append((score, category))

if st.button("🎯 Auswerten"):

    atzig = 0
    mausig = 0
    fotzig = 0

    # Getränk

    if drink == "Club Mate":
        atzig += 10

    elif drink == "Matcha":
        atzig += 5
        mausig += 5

    elif drink == "Tee":
        mausig += 10

    elif drink == "Cappuccino":
        mausig += 8

    elif drink == "Filterkaffee schwarz":
        fotzig += 10

    elif drink == "Cola Zero":
        fotzig += 6

    # Schlaf

    if sleep == "5-6 Stunden":
        fotzig += 5

    elif sleep == "7 Stunden":
        atzig += 5

    else:
        mausig += 5

    # Tier

    if animal == "Waschbär":
        atzig += 8

    elif animal == "Capybara":
        mausig += 8

    else:
        fotzig += 8

    # Wohnung

    if home == "Kreatives Chaos":
        atzig += 7

    elif home == "Gemütlich":
        mausig += 7

    else:
        fotzig += 7

    # Beruf

    if job in ["Fotograf", "Barkeeper"]:
        atzig += 8

    elif job in ["Lehrer", "Tierpfleger"]:
        mausig += 8

    else:
        fotzig += 8
        # Kleidungsstil

    if style == "Second-Hand, Stofftasche, Sneaker":
        atzig += 8

    elif style == "Bequem und gemütlich":
        mausig += 8

    elif style == "Schlicht und dunkel":
        fotzig += 8

    elif style == "Outdoor-Jacke ohne Outdoor-Aktivität":
        atzig += 4
        mausig += 4

    elif style == "Business Casual":
        fotzig += 6

# Musik

    if music == "Indie / Alternative":
        atzig += 8

    elif music == "Singer-Songwriter":
        mausig += 8

    elif music == "Techno":
        atzig += 8

    elif music == "Jazz / Klassik":
        fotzig += 6

    elif music == "Deutschrap":
        fotzig += 8

    elif music == "Alles quer durcheinander":
        atzig += 4
        mausig += 4

    # Kaffee

    if coffee == "Schwarz":
        fotzig += 8

    elif coffee == "Cappuccino":
        mausig += 6

    elif coffee == "Flat White":
        atzig += 6

    elif coffee == "Hafermilch-Kaffee":
        atzig += 3
        mausig += 3

    elif coffee == "Ich trinke keinen Kaffee":
        mausig += 4

# Einkauf

    if shopping == "Irgendetwas Neues zum Probieren":
        atzig += 6

    elif shopping == "Snacks für andere":
        mausig += 6

    else:
        fotzig += 6

# Regen

    if rain == "Mal schauen, was man trotzdem erleben kann":
        atzig += 6

    elif rain == "Tee und Kuscheldecke":
        mausig += 6

    else:
        fotzig += 6

# Tabs

    if tabs == "31+":
        atzig += 6

    elif tabs == "16-30":
        atzig += 3
        fotzig += 2

    elif tabs == "6-15":
        mausig += 2

    else:
        fotzig += 4

# Party

    if party == "Wer hat die Musik übernommen?":
        atzig += 6

    elif party == "Hat jeder genug zu essen?":
        mausig += 6

    else:
        fotzig += 6

    # Mobilität

    if transport == "Fahrrad":
        atzig += 5

    elif transport == "Zu Fuß":
        mausig += 5

    else:
        fotzig += 5
    for score, category in answers:

        if category == "atzig":
            atzig += score

        elif category == "mausig":
            mausig += score

        else:
            fotzig += score

    total = atzig + mausig + fotzig

    atzig_pct = atzig / total * 100
    mausig_pct = mausig / total * 100
    fotzig_pct = fotzig / total * 100

    st.header(f"Ergebnis für {name}")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("🔥 Atzig", f"{atzig_pct:.1f}%")

    with col2:
        st.metric("🐭 Mausig", f"{mausig_pct:.1f}%")

    with col3:
        st.metric("😈 Fotzig", f"{fotzig_pct:.1f}%")

    dominant = max(
        {
            "Atzig": atzig_pct,
            "Mausig": mausig_pct,
            "Fotzig": fotzig_pct
        },
        key=lambda x: {
            "Atzig": atzig_pct,
            "Mausig": mausig_pct,
            "Fotzig": fotzig_pct
        }[x]
    )

    if dominant == "Atzig":
        st.success(
            "🔥 Du bist überwiegend ATZIG. Abenteuer, Chaos und spontane Ideen sind dein Element."
        )

    elif dominant == "Mausig":
        st.success(
            "🐭 Du bist überwiegend MAUSIG. Harmonie, Zusammenhalt und Fürsorge stehen bei dir hoch im Kurs."
        )

    else:
        st.success(
            "😈 Du bist überwiegend FOTZIG. Direkt, frech und immer für einen Kommentar zu haben."
        )
    if atzig_pct > 40 and mausig_pct > 40:
        st.header("🔥🐭 Chaos-Maus")

    elif mausig_pct > 40 and fotzig_pct > 40:
        st.header("🐭😈 Diplomatischer Frechdachs")

    elif atzig_pct > 40 and fotzig_pct > 40:
        st.header("🔥😈 Agent des kontrollierten Chaos")

    elif atzig_pct > 45:
        st.header("🔥 Mate-Goblin")

    elif mausig_pct > 45:
        st.header("🐭 Kuschelmaus")

    elif fotzig_pct > 45:
        st.header("😈 Diskussionsminister")

    else:
        st.header("🦝 Unberechenbare Legende")

    fig = go.Figure()

    fig.add_trace(
        go.Scatterternary(
            a=[atzig_pct],
            b=[mausig_pct],
            c=[fotzig_pct],
            mode="markers+text",
            text=[name],
            textposition="top center",
            marker=dict(
                size=20,
                color="purple"
            )
        )
    )

    fig.update_layout(
        ternary=dict(
            sum=100,
            aaxis=dict(title="🔥 Atzig"),
            baxis=dict(title="🐭 Mausig"),
            caxis=dict(title="😈 Fotzig")
        ),
        height=700
    )

    st.plotly_chart(fig, use_container_width=True)
    
