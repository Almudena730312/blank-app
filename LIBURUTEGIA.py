import streamlit as st
from datetime import date, timedelta

st.title("📚 GORBEIA ESKOLAKO LIBURUTEGIAREN KUDEAKETA SISTEMA")

# Inbentarioa Streamlit session_state-n
if 'liburuen_inbentarioa' not in st.session_state:
    st.session_state.liburuen_inbentarioa = []

def erakutsi_menua():
    aukera = st.sidebar.radio(
        "Zer egin nahi duzu?",
        (
            "➕ Liburu berria gehitu",
            "🔍 Liburua bilatu izenburuaren arabera",
            "🏠 Liburuen mailegutza",
            "🔄 Liburuen itzultzea",
            "📚 Liburuen inbentarioa",
            "❌ Liburua ezabatu",
            "🔔 Abisua emateko (30 egunetik gorako maileguak)",
            "🚪 Irten"
        )
    )
    return aukera

def gehitu_liburua():
    st.subheader("➕ Liburu Berria Gehitu")
    izenburua_input = st.text_input("Liburuaren izenburua").strip().title()
    if izenburua_input:
        liburu_existentea = next((l for l in st.session_state.liburuen_inbentarioa if l['izenburua'].lower() == izenburua_input.lower()), None)
        if liburu_existentea:
            st.warning(f"⚠️ '{liburu_existentea['izenburua']}' liburua dagoeneko badago inbentarioan.")
            st.write(f"Egilea: {liburu_existentea['egilea']}")
            st.write(f"Generoa: {liburu_existentea['generoa']}")
            st.write(f"Ale erabilgarriak: {liburu_existentea['stock']}")
            st.write(f"Maileguan: {liburu_existentea['maileguan']}")
            aukera = st.radio("Zer egin nahi duzu?", ["Ale kopurua eguneratu", "Datu guztiak aldatu", "Ezertan ez aldatu"])
            if aukera == "Ale kopurua eguneratu":
                gehigarri = st.number_input("Zenbat ale gehitu nahi dituzu?", min_value=1, step=1)
                if st.button("Gehitu aleak"):
                    liburu_existentea['stock'] += gehigarri
                    st.success(f"{gehigarri} ale gehitu dira. Guztira: {liburu_existentea['stock']} ale.")
            elif aukera == "Datu guztiak aldatu":
                egilea = st.text_input("Egilea (berria)", value=liburu_existentea['egilea']).strip().title()
                generoa = st.text_input("Generoa (berria)", value=liburu_existentea['generoa']).strip().title()
                stock = st.number_input("Zenbat ale erabilgarri daude orain guztira?", min_value=0, step=1, value=liburu_existentea['stock'])
                if st.button("Eguneratu liburua"):
                    liburu_existentea['egilea'] = egilea
                    liburu_existentea['generoa'] = generoa
                    liburu_existentea['stock'] = stock
                    st.success("Liburuaren datuak eguneratu dira.")
        else:
            with st.form("liburu_berria"):
                egilea = st.text_input("Egilea").strip().title()
                generoa = st.text_input("Generoa").strip().title()
                kokapena = st.text_input("Kokapena (armairua, apala...)").strip().title()
                stock = st.number_input("Ale kopurua", min_value=1, step=1)
                submit = st.form_submit_button("Liburua gehitu")
                if submit:
                    liburu_berria = {
                        'izenburua': izenburua_input,
                        'egilea': egilea,
                        'generoa': generoa,
                        'kokapena': kokapena,
                        'stock': stock,
                        'maileguan': 0,
                        'maileguak': []
                    }
                    st.session_state.liburuen_inbentarioa.append(liburu_berria)
                    st.success(f"✅ '{izenburua_input}' liburua arrakastaz gehitu da.")

def bilatu_liburua():
    st.subheader(" 🔍 Liburua Bilatu")
    bilatu = st.text_input("Sartu bilatu nahi duzun liburuaren izenburua").strip().title()
    if bilatu:
        for liburu in st.session_state.liburuen_inbentarioa:
            if liburu['izenburua'] == bilatu:
                st.success("Liburua aurkitu da:")
                st.write(f"Izenburua: {liburu['izenburua']}")
                st.write(f"Egilea: {liburu['egilea']}")
                st.write(f"Generoa: {liburu['generoa']}")
                st.write(f"Erabilgarri: {liburu['stock']}")
                st.write(f"Maileguan: {liburu['maileguan']}")
                return
        st.error(f"'{bilatu}' ez da aurkitu.")

def maileguan_eman():
    st.subheader(" 🏠 Liburua Maileguan")
    izenburua_input = st.text_input("Zein liburu eman nahi duzu maileguan?").strip().title()
    if izenburua_input:
        liburu = next((l for l in st.session_state.liburuen_inbentarioa if l['izenburua'].lower() == izenburua_input.lower()), None)
        if liburu:
            st.write(f"Liburu erabilgarriak: {liburu['stock']}")
            kopurua = st.number_input("Zenbat ale eman nahi dituzu?", min_value=1, max_value=liburu['stock'], step=1)
            izen_abizenak = st.text_input("Hartzailearen izen-abizenak").strip().title()
            maila = st.text_input("Maila (adib. LH3)").strip().upper()
            if st.button("Eman maileguan"):
                if kopurua > 0 and kopurua <= liburu['stock']:
                    mailegu_data = date.today()
                    itzultze_data = mailegu_data + timedelta(days=14)
                    mailegua = {
                        'izen_abizenak': izen_abizenak,
                        'maila': maila,
                        'mailegu_data': mailegu_data,
                        'itzultze_data': itzultze_data,
                        'kopurua': kopurua
                    }
                    liburu['maileguan'] += kopurua
                    liburu['stock'] -= kopurua
                    liburu['maileguak'].append(mailegua)
                    st.success(f"✅ '{liburu['izenburua']}' liburua maileguan eman da:\n- Hartzailea: {izen_abizenak} ({maila})\n- Ale kopurua: {kopurua}\n- Mailegutza-data: {mailegu_data}\n- Itzultze-data: {itzultze_data}")
                else:
                    st.error("❌ Ale kopuru baliogabea.")
        else:
            st.error(f"❌ '{izenburua_input}' izeneko libururik ez da aurkitu.")

def itzuli_liburua():
    st.subheader(" 🔄 Liburua Itzuli")
    izenburua = st.text_input("Zein liburu itzuli nahi duzu?").strip().title()
    if izenburua:
        liburu = next((l for l in st.session_state.liburuen_inbentarioa if l['izenburua'] == izenburua), None)
        if liburu:
            if liburu['maileguan'] > 0:
                kopurua = st.number_input("Zenbat ale itzuli nahi dituzu?", min_value=1, max_value=liburu['maileguan'], step=1)
                if st.button("Itzuli aleak"):
                    liburu['stock'] += kopurua
                    liburu['maileguan'] -= kopurua
                    st.success(f"✅ '{izenburua}' liburutik {kopurua} ale itzuli dira.")
            else:
                st.info("Ez dago maileguan libururik.")
        else:
            st.error(f"'{izenburua}' ez da aurkitu.")

def erakutsi_inbentarioa():
    st.subheader("📚 LIBURUEN INBENTARIOA")
    if not st.session_state.liburuen_inbentarioa:
        st.info("Inbentarioa hutsik dago.")
        return
    for i, liburu in enumerate(st.session_state.liburuen_inbentarioa, start=1):
        st.write(f"**Liburua #{i}:**")
        st.write(f"- Izenburua: {liburu['izenburua']}")
        st.write(f"- Egilea: {liburu['egilea']}")
        st.write(f"- Generoa: {liburu['generoa']}")
        st.write(f"- Kokapena: {liburu.get('kokapena', 'Ezezaguna')}")
        st.write(f"- Erabilgarri: {liburu['stock']}")
        st.write(f"- Maileguan: {liburu['maileguan']}")

def ezabatu_liburua():
    st.subheader("❌ Liburua Ezabatu")
    izenburua = st.text_input("Zein liburu ezabatu nahi duzu?").strip().title()
    if izenburua:
        for liburu in st.session_state.liburuen_inbentarioa:
            if liburu['izenburua'] == izenburua:
                if st.button("Ezabatu"):
                    st.session_state.liburuen_inbentarioa.remove(liburu)
                    st.success(f"'{izenburua}' ezabatu da inbentariotik.")
                return
        st.error(f"'{izenburua}' ez da aurkitu.")

def abisuak_eman():
    st.subheader("🔔 30 egunetik gorako maileguak")
    gaur = date.today()
    abisu_zerrenda = []
    for liburu in st.session_state.liburuen_inbentarioa:
        for m in liburu['maileguak']:
            egunak = (gaur - m['mailegu_data']).days
            if egunak > 30:
                abisu_zerrenda.append({
                    'izenburua': liburu['izenburua'],
                    'hartzailea': m['izen_abizenak'],
                    'maila': m['maila'],
                    'hartze_data': m['mailegu_data'],
                    'egunak': egunak
                })
    if not abisu_zerrenda:
        st.success("🎉 Ez dago 30 egunetik gorako mailegurik.")
        return
    abisu_zerrenda.sort(key=lambda x: x['hartze_data'])
    st.warning(f"🔔 {len(abisu_zerrenda)} mailegu aurkitu dira 30 egun baino gehiago dituztenak:")
    for i, abisu in enumerate(abisu_zerrenda, start=1):
        st.write(f"{i}.- {abisu['hartzailea']} ({abisu['maila']})")
        st.write(f"     Liburua: {abisu['izenburua']}")
        st.write(f"     Hartze data: {abisu['hartze_data']} ({abisu['egunak']} egun)")

# Menu nagusia
aukera = erakutsi_menua()
if aukera == "➕ Liburu berria gehitu":
    gehitu_liburua()
elif aukera == "🔍 Liburua bilatu izenburuaren arabera":
    bilatu_liburua()
elif aukera == "🏠 Liburuen mailegutza":
    maileguan_eman()
elif aukera == "🔄 Liburuen itzultzea":
    itzuli_liburua()
elif aukera == "📚 Liburuen inbentarioa":
    erakutsi_inbentarioa()
elif aukera == "❌ Liburua ezabatu":
    ezabatu_liburua()
elif aukera == "🔔 Abisua emateko (30 egunetik gorako maileguak)":
    abisuak_eman()
elif aukera == "🚪 Irten":
    st.info("Eskerrik asko erabiltzeagatik!")