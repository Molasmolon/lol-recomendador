import streamlit as st
from recomendador import cargar_campeones, recomendar_con_puntaje, recomendar_por_dos_roles, recomendar_por_perfil
st.set_page_config(page_title="LoL Recomendador", page_icon="⚔️", layout="wide")

st.title("⚔️ Recomendador de Campeones — League of Legends")
st.markdown("Encuentra tu campeón ideal según tu rol y estilo de juego.")

campeones = cargar_campeones()

roles_disponibles = ["Mage", "Fighter", "Assassin", "Tank", "Support", "Marksman"]
# ─────────────────────────────────────────────
# SECCIÓN 1 — Recomendación por perfil de jugador
# ─────────────────────────────────────────────
st.markdown("---")
st.subheader("🎯 ¿Qué campeón se adapta a ti?")

roles_disponibles = ["Mage", "Fighter", "Assassin", "Tank", "Support", "Marksman"]

col1, col2 = st.columns(2)

with col1:
    rol_principal = st.selectbox(
        "¿Qué tipo de campeón juegas?",
        roles_disponibles,
        key="rol_principal"
    )

with col2:
    estilo_juego = st.selectbox(
        "¿Cómo los juegas?",
        roles_disponibles,
        key="estilo_juego"
    )

if st.button("🔍 Encontrar mis campeones", use_container_width=True):
    if rol_principal == estilo_juego:
        st.warning("Elige un estilo de juego diferente a tu rol principal para obtener recomendaciones más interesantes.")
    else:
        resultado, aviso = recomendar_por_perfil(rol_principal, estilo_juego, campeones)

        if resultado is None:
            st.error(f"No encontré campeones con el rol {rol_principal}.")
        else:
            if aviso:
                st.warning(f"Solo encontré {resultado['total']} campeones que sean {rol_principal}. Los grupos pueden ser más pequeños de lo normal.")

            st.success(f"Encontré {resultado['total']} campeones {rol_principal} ordenados por su estilo {estilo_juego}.")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.markdown(f"### ✨ Más {estilo_juego}")
                st.caption(f"Mayor puntuación de {estilo_juego}")
                for c in resultado['top']:
                    with st.expander(c['nombre']):
                        imagen_url = f"https://ddragon.leagueoflegends.com/cdn/14.1.1/img/champion/{c['id']}.png"
                        st.image(imagen_url, width=60)
                        st.write(f"**Roles:** {', '.join(c['tags'])}")
                        st.metric("Puntuación", f"{c[resultado['stat_estilo']]}/10")
                        st.write(f"**Dificultad:** {c['dificultad']}/10")

            with col2:
                st.markdown(f"### ⚖️ Equilibrados")
                st.caption(f"Balance entre {rol_principal} y {estilo_juego}")
                for c in resultado['medio']:
                    with st.expander(c['nombre']):
                        imagen_url = f"https://ddragon.leagueoflegends.com/cdn/14.1.1/img/champion/{c['id']}.png"
                        st.image(imagen_url, width=60)
                        st.write(f"**Roles:** {', '.join(c['tags'])}")
                        st.metric("Puntuación", f"{c[resultado['stat_estilo']]}/10")
                        st.write(f"**Dificultad:** {c['dificultad']}/10")

            with col3:
                st.markdown(f"### 🛡️ Más {rol_principal}")
                st.caption(f"Menor puntuación de {estilo_juego}, más puro como {rol_principal}")
                for c in resultado['bottom']:
                    with st.expander(c['nombre']):
                        imagen_url = f"https://ddragon.leagueoflegends.com/cdn/14.1.1/img/champion/{c['id']}.png"
                        st.image(imagen_url, width=60)
                        st.write(f"**Roles:** {', '.join(c['tags'])}")
                        st.metric("Puntuación", f"{c[resultado['stat_estilo']]}/10")
                        st.write(f"**Dificultad:** {c['dificultad']}/10")
# ─────────────────────────────────────────────
# SECCIÓN 2 — Búsqueda por combinación de roles
# ─────────────────────────────────────────────
st.markdown("---")
st.subheader("⚔️ ¿Qué campeones son dos roles a la vez?")

col1, col2, col3 = st.columns(3)

with col1:
    rol1 = st.selectbox("Primer rol", roles_disponibles, key="rol1")
with col2:
    rol2 = st.selectbox("Segundo rol", roles_disponibles, key="rol2")
with col3:
    dificultad_combo = st.slider("Dificultad máxima", 1, 10, 10, key="dif_combo")

if st.button("🔍 Buscar combinación", use_container_width=True):
    if rol1 == rol2:
        st.warning("Elige dos roles diferentes.")
    else:
        resultado = recomendar_por_dos_roles(rol1, rol2, dificultad_combo, campeones)

        if resultado is None:
            st.error(f"No hay campeones que sean {rol1} y {rol2} a la vez.")
        else:
            st.success(f"Se encontraron {len(resultado['todos'])} campeones que son {rol1} y {rol2} a la vez.")

            nombres = [c['nombre'] for c in resultado['todos']]
            st.write(", ".join(nombres))

            st.markdown("---")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.markdown(f"### 🛡️ Más {rol1}")
                for c in resultado['mas_rol1']:
                    with st.expander(c['nombre']):
                        imagen_url = f"https://ddragon.leagueoflegends.com/cdn/14.1.1/img/champion/{c['id']}.png"
                        st.image(imagen_url, width=60)
                        st.write(f"**Roles:** {', '.join(c['tags'])}")
                        st.write(f"**Dificultad:** {c['dificultad']}/10")

            with col2:
                st.markdown(f"### ⚖️ Equilibrados")
                for c in resultado['equilibrados']:
                    with st.expander(c['nombre']):
                        imagen_url = f"https://ddragon.leagueoflegends.com/cdn/14.1.1/img/champion/{c['id']}.png"
                        st.image(imagen_url, width=60)
                        st.write(f"**Roles:** {', '.join(c['tags'])}")
                        st.write(f"**Dificultad:** {c['dificultad']}/10")

            with col3:
                st.markdown(f"### ✨ Más {rol2}")
                for c in resultado['mas_rol2']:
                    with st.expander(c['nombre']):
                        imagen_url = f"https://ddragon.leagueoflegends.com/cdn/14.1.1/img/champion/{c['id']}.png"
                        st.image(imagen_url, width=60)
                        st.write(f"**Roles:** {', '.join(c['tags'])}")
                        st.write(f"**Dificultad:** {c['dificultad']}/10")


# ─────────────────────────────────────────────
# SECCIÓN 3 — Buscador individual
# ─────────────────────────────────────────────
st.markdown("---")
st.subheader("🔎 Buscar campeón")

busqueda = st.text_input("Escribe el nombre del campeón", key="busqueda")

if busqueda:
    coincidencias = [c for c in campeones if busqueda.lower() in c['nombre'].lower()]

    if not coincidencias:
        st.warning("No encontré ese campeón, verifica el nombre.")
    else:
        st.markdown(f"**{len(coincidencias)} resultado(s):**")
        
        # Mostrar sugerencias como grid de botones con foto
        cols = st.columns(6)
        for i, c in enumerate(coincidencias[:12]):
            with cols[i % 6]:
                imagen_url = f"https://ddragon.leagueoflegends.com/cdn/14.1.1/img/champion/{c['id']}.png"
                st.image(imagen_url, width=60)
                if st.button(c['nombre'], key=f"btn_{c['id']}"):
                    st.session_state['campeon_seleccionado'] = c['id']

# Mostrar detalle del campeón seleccionado
if 'campeon_seleccionado' in st.session_state:
    seleccionado = next(
        (c for c in campeones if c['id'] == st.session_state['campeon_seleccionado']),
        None
    )

    if seleccionado:
        st.markdown("---")
        col1, col2 = st.columns([1, 3])

        with col1:
            imagen_url = f"https://ddragon.leagueoflegends.com/cdn/14.1.1/img/champion/{seleccionado['id']}.png"
            st.image(imagen_url, width=120)

        with col2:
            st.markdown(f"### {seleccionado['nombre']} — {seleccionado['titulo']}")
            st.write(f"**Roles:** {', '.join(seleccionado['tags'])}")
            st.write(f"**Recurso:** {seleccionado['recurso']}")
            st.write(f"**Dificultad:** {seleccionado['dificultad']}/10")

            c1, c2, c3, c4 = st.columns(4)
            c1.metric("HP", seleccionado['hp'])
            c2.metric("Ataque", seleccionado['ataque'])
            c3.metric("Armor", seleccionado['armor'])
            c4.metric("Velocidad", seleccionado['velocidad'])

            c5, c6, c7 = st.columns(3)
            c5.metric("Magia", f"{seleccionado['magia']}/10")
            c6.metric("Defensa", f"{seleccionado['defensa_info']}/10")
            c7.metric("Ataque info", f"{seleccionado['ataque_info']}/10")

# ─────────────────────────────────────────────
# SECCIÓN 4 — Estadísticas generales
# ─────────────────────────────────────────────
st.markdown("---")
st.subheader("📊 Estadísticas generales")

col1, col2, col3 = st.columns(3)
col1.metric("Total campeones", len(campeones))
col2.metric("HP promedio", round(sum(c['hp'] for c in campeones) / len(campeones), 1))
col3.metric("Dificultad promedio", round(sum(c['dificultad'] for c in campeones) / len(campeones), 1))

roles_count = {}
for c in campeones:
    for tag in c['tags']:
        roles_count[tag] = roles_count.get(tag, 0) + 1

st.markdown("**Distribución de campeones por rol:**")
for rol_nombre, cantidad in sorted(roles_count.items(), key=lambda x: x[1], reverse=True):
    st.progress(cantidad / len(campeones), text=f"{rol_nombre}: {cantidad} campeones")