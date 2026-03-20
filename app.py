import streamlit as st
import pandas as pd
import requests
import folium
from streamlit_folium import st_folium

# CONFIG
st.set_page_config(
    page_title="PaleontoData",
    layout="wide",
    page_icon="🦖"
)

# HEADER
st.title("🦖 PaleontoData")
st.subheader("Dashboard Interativo de Biodiversidade Fóssil")

st.markdown("""
Sistema para exploração de dados paleobiológicos em tempo real, 
integrando a API da Paleobiology Database com visualização geográfica.
""")

# SIDEBAR
st.sidebar.title("⚙️ Painel de Controle")
st.sidebar.markdown("---")

taxons_options = [
    "Dinosauria", "Theropoda", "Sauropodomorpha",
    "Cetacea", "Trilobita", "Mammalia"
]

taxon = st.sidebar.selectbox(
    "🧬 Grupo Taxonômico",
    options=taxons_options
)

limit = st.sidebar.slider("📊 Nº de Registros", 10, 500, 100)

st.sidebar.markdown("---")
st.sidebar.markdown("📘 **TCC - PaleontoData**")
st.sidebar.markdown("Autor: Seu Nome")

# DATA LOADING
@st.cache_data
def load_data(taxon_name, limit_count):
    url = f"https://paleobiodb.org/data1.2/occs/list.json?base_name={taxon_name}&show=coords,ident,loc&limit={limit_count}"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json().get('records', [])
            return pd.DataFrame(data)
        else:
            st.error(f"Erro na API: {response.status_code}")
            return pd.DataFrame()

    except Exception as e:
        st.error(f"Erro de conexão: {e}")
        return pd.DataFrame()

df = load_data(taxon, limit)

# PROCESSAMENTO
if not df.empty:

    df['lat'] = pd.to_numeric(df['lat'], errors='coerce')
    df['lng'] = pd.to_numeric(df['lng'], errors='coerce')
    df = df.dropna(subset=['lat', 'lng'])

    # LAYOUT PRINCIPAL
    col1, col2, col3 = st.columns(3)

    col1.metric("📊 Ocorrências", len(df))
    col2.metric("🌍 Países", df['cc'].nunique() if 'cc' in df else 0)
    col3.metric("🧬 Táxons únicos", df['tna'].nunique())

    st.markdown("---")

    # GRÁFICO
    colA, colB = st.columns([1, 2])

    with colA:
        st.subheader("📈 Top Táxons")
        st.bar_chart(df['tna'].value_counts().head(10))

    with colB:
        st.subheader("🌍 Mapa de Ocorrências")

        m = folium.Map(
            location=[df.lat.mean(), df.lng.mean()],
            zoom_start=2,
            tiles="CartoDB positron"
        )

        for _, row in df.iterrows():
            folium.CircleMarker(
                location=[row['lat'], row['lng']],
                radius=4,
                popup=row['tna'],
                color="#FF4B4B",
                fill=True,
                fill_opacity=0.7
            ).add_to(m)

        st_folium(m, width=800, height=500)

    st.markdown("---")

    # TABELA + DOWNLOAD
    st.subheader("📋 Dados detalhados")

    st.dataframe(
        df[['tna', 'lat', 'lng']].rename(columns={
            'tna': 'Táxon',
            'lat': 'Latitude',
            'lng': 'Longitude'
        }),
        use_container_width=True
    )

    st.download_button(
        "📥 Baixar CSV",
        df.to_csv(index=False),
        file_name="dados_paleontologicos.csv"
    )

    # EXPLICAÇÃO
    with st.expander("ℹ️ Sobre os dados"):
        st.write("""
        Dados provenientes da Paleobiology Database (PBDB).
        Representam ocorrências fósseis georreferenciadas.
        """)

    st.caption("⚙️ Dados tratados: remoção de nulos e conversão de coordenadas.")

else:
    st.error("Nenhum dado encontrado.")