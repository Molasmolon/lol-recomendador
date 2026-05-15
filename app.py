import streamlit as st
from recomendador import cargar_campeones, recomendar_con_puntaje

st.set_page_config(page_title="LoL Recomendador", page_icon="⚔️", layout="wide")

st.title("⚔️ Recomendador de Campeones — League of Legends")
st.markdown("Encuentra tu campeón ideal según tu rol, estilo de juego y nivel de experiencia.")

campeones = cargar_campeones()

st.markdown("---")
col1, col2, col3 = st.columns(3)

with col1:
    rol = st.selectbox(
        "¿Cuál es tu rol?",
        ["Mage", "Fighter", "Assassin", "Tank", "Support", "Marksman"]
    )

with col2:
    estilo = st.selectbox(
        "¿Cuál es tu estilo?",
        ["tanque", "daño físico", "mago", "movilidad"]
    )

with col3:
    dificultad_max = st.slider(
        "Dificultad máxima",
        min_value=1,
        max_value=10,
        value=10,
        help="Filtra campeones según qué tan difíciles son de jugar"
    )

st.markdown("---")

if st.button("🔍 Recomendar campeones", use_container_width=True):
    resultados = recomendar_con_puntaje(rol, estilo, dificultad_max, campeones)
    
    if resultados:
        st.success(f"Top {len(resultados)} campeones recomendados para ti:")
        
        for i, campeon in enumerate(resultados):
            with st.expander(f"#{i+1} — {campeon['nombre']} | {campeon['titulo']}", expanded=i==0):
                imagen_url = f"https://ddragon.leagueoflegends.com/cdn/14.1.1/img/champion/{campeon['id']}.png"
                st.image(imagen_url, width=80)
                col1, col2, col3, col4 = st.columns(4)
                col1.metric("HP", campeon['hp'])
                col2.metric("Ataque", campeon['ataque'])
                col3.metric("Dificultad", f"{campeon['dificultad']}/10")
                col4.metric("Recurso", campeon['recurso'])
                
                st.markdown("**Estadísticas de rol:**")
                col5, col6, col7 = st.columns(3)
                col5.metric("Magia", f"{campeon['magia']}/10")
                col6.metric("Defensa", f"{campeon['defensa_info']}/10")
                col7.metric("Ataque", f"{campeon['ataque_info']}/10")
                
                st.progress(
                    min(campeon['puntaje'] / max(r['puntaje'] for r in resultados), 1.0),
                    text=f"Compatibilidad: {campeon['puntaje']} pts"
                )
                st.caption(f"Roles: {', '.join(campeon['tags'])}")
    else:
        st.warning("No encontré campeones con esa combinación. Intenta subir la dificultad máxima o cambiar el estilo.")

st.markdown("---")
st.subheader("⚔️ Comparar dos campeones")

nombres = [c['nombre'] for c in campeones]
col1, col2 = st.columns(2)

with col1:
    campeon1_nombre = st.selectbox("Campeón 1", nombres, key="c1")
with col2:
    campeon2_nombre = st.selectbox("Campeón 2", nombres, key="c2")

if st.button("Comparar", use_container_width=True):
    c1 = next(c for c in campeones if c['nombre'] == campeon1_nombre)
    c2 = next(c for c in campeones if c['nombre'] == campeon2_nombre)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"### {c1['nombre']}")
        imagen_url1 = f"https://ddragon.leagueoflegends.com/cdn/14.1.1/img/champion/{c1['id']}.png"
        st.image(imagen_url1, width=80)
        st.metric("HP", c1['hp'], delta=round(c1['hp'] - c2['hp'], 1))
        st.metric("Ataque", c1['ataque'], delta=round(c1['ataque'] - c2['ataque'], 1))
        st.metric("Armor", c1['armor'], delta=round(c1['armor'] - c2['armor'], 1))
        st.metric("Dificultad", f"{c1['dificultad']}/10")
    
    with col2:
        st.markdown(f"### {c2['nombre']}")
        imagen_url2 = f"https://ddragon.leagueoflegends.com/cdn/14.1.1/img/champion/{c2['id']}.png"
        st.image(imagen_url2, width=80)
        st.metric("HP", c2['hp'], delta=round(c2['hp'] - c1['hp'], 1))
        st.metric("Ataque", c2['ataque'], delta=round(c2['ataque'] - c1['ataque'], 1))
        st.metric("Armor", c2['armor'], delta=round(c2['armor'] - c1['armor'], 1))
        st.metric("Dificultad", f"{c2['dificultad']}/10")


st.markdown("---")
st.subheader("🔎 Buscar campeón")

busqueda = st.text_input("Escribe el nombre del campeón")

if busqueda:
    resultado = next((c for c in campeones if busqueda.lower() in c['nombre'].lower()), None)
    
    if resultado:
        col1, col2 = st.columns([1, 3])
        with col1:
            imagen_url = f"https://ddragon.leagueoflegends.com/cdn/14.1.1/img/champion/{resultado['id']}.png"
            st.image(imagen_url, width=100)
        with col2:
            st.markdown(f"### {resultado['nombre']} — {resultado['titulo']}")
            st.write(f"**Roles:** {', '.join(resultado['tags'])}")
            st.write(f"**Recurso:** {resultado['recurso']}")
            st.write(f"**Dificultad:** {resultado['dificultad']}/10")
            st.write(f"**HP:** {resultado['hp']} | **Ataque:** {resultado['ataque']} | **Armor:** {resultado['armor']}")
    else:
        st.warning("No encontré ese campeón, verifica el nombre.")

st.markdown("---")
st.subheader("📊 Estadísticas generales del dataset")

col1, col2, col3 = st.columns(3)
col1.metric("Total campeones", len(campeones))
col2.metric("HP promedio", round(sum(c['hp'] for c in campeones) / len(campeones), 1))
col3.metric("Dificultad promedio", round(sum(c['dificultad'] for c in campeones) / len(campeones), 1))

roles_disponibles = {}
for c in campeones:
    for tag in c['tags']:
        roles_disponibles[tag] = roles_disponibles.get(tag, 0) + 1

st.markdown("**Distribución de campeones por rol:**")
for rol_nombre, cantidad in sorted(roles_disponibles.items(), key=lambda x: x[1], reverse=True):
    st.progress(cantidad / len(campeones), text=f"{rol_nombre}: {cantidad} campeones")