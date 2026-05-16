# 🎮 Recomendador de Campeones — League of Legends

## Descripción
Aplicación web interactiva que recomienda campeones de League of Legends
según el rol, estilo de juego y nivel de dificultad del usuario. Consume
datos en tiempo real desde la API pública oficial de Riot Games con
información de 166 campeones.

## Vista previa
![App](images/preview.png)

## Tecnologías utilizadas
| Herramienta | Uso |
|-------------|-----|
| Python 3.14 | Lógica principal y procesamiento |
| Requests | Consumo de API REST externa |
| Streamlit | Interfaz web interactiva |
| JSON | Almacenamiento local de datos |
| Riot Games Data Dragon API | Fuente oficial de datos de campeones |
| Git & GitHub | Control de versiones |

## Estructura del proyecto
\```
lol-recomendador/
├── data/
│   └── champions.json
├── images/
│   └── preview.png
├── .gitignore
├── app.py
├── obtener_datos.py
├── README.md 
├── recomendador.py
└── requirements.txt
\```

## Funcionalidades

### 🎯 Recomendación por perfil de jugador
- Elige tu rol principal: Tank, Fighter, Assassin, Mage, Support, Marksman
- Elige cómo los juegas: Tank, Fighter, Assassin, Mage, Support, Marksman
- El sistema filtra campeones por rol principal y los ordena por la
  puntuación oficial del estilo de juego
- Muestra 3 grupos de resultados:
  - Top 5 → los que más se acercan al estilo de juego
  - Equilibrados → balance entre rol y estilo
  - Bottom 5 → los más puros en el rol principal

### ⚔️ Búsqueda por combinación de roles
- Elige dos roles y el sistema muestra campeones que los tienen ambos
- Divide los resultados en tres grupos:
  - Más del primer rol
  - Equilibrados
  - Más del segundo rol

### 🔎 Buscador con sugerencias visuales
- Escribe letras y aparecen sugerencias en tiempo real
- Cada sugerencia muestra la foto oficial del campeón
- Al hacer clic se despliega la ficha completa con todas sus estadísticas

### 📊 Estadísticas generales
- Total de campeones, HP promedio y dificultad promedio
- Distribución de campeones por rol con barras de progreso

## Algoritmo de recomendación
Los campeones se filtran por rol principal y se ordenan por la puntuación
oficial que Riot Games asigna a cada estilo de juego en su API pública.
Los puntajes van del 1 al 10 y son asignados directamente por Riot, sin
fórmulas adicionales.

## Cómo correrlo localmente
1. Clona el repositorio
2. Instala las dependencias:
\```
pip install -r requirements.txt
\```
3. Descarga los datos de campeones:
\```
python obtener_datos.py
\```
4. Corre la aplicación:
\```
python -m streamlit run app.py
\```

## Conceptos aplicados
- Consumo de APIs REST externas
- Algoritmo de recomendación basado en datos oficiales
- Programación funcional con funciones reutilizables
- Desarrollo de interfaces web sin frontend tradicional
- Manejo y persistencia de archivos JSON
- Gestión de estado con Streamlit session_state

## Autor
Rafael Rodriguez — Ingeniería en Gestión y Desarrollo de Software
Universidad Tecnológica de Tecámac (UTTEC)