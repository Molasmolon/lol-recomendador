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