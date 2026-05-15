import json

def cargar_campeones():
    with open('data/champions.json', 'r', encoding='utf-8') as f:
        datos = json.load(f)
    
    campeones = []
    for nombre, info in datos['data'].items():
        campeon = {
            'nombre': info['name'],
            'titulo': info['title'],
            'tags': info['tags'],
            'dificultad': info['info']['difficulty'],
            'magia': info['info']['magic'],
            'ataque_info': info['info']['attack'],
            'defensa_info': info['info']['defense'],
            'hp': info['stats']['hp'],
            'ataque': info['stats']['attackdamage'],
            'armor': info['stats']['armor'],
            'velocidad': info['stats']['attackspeed'],
            'movespeed': info['stats']['movespeed'],
            'mana': info['stats']['mp'],
            'rango': info['stats']['attackrange'],
            'recurso': info['partype'],
            'id': info['id']
        }
        campeones.append(campeon)
    
    return campeones

def recomendar(rol, estilo, campeones):
    resultados = []
    
    for campeon in campeones:
        if rol in campeon['tags']:
            if estilo == 'tanque' and campeon['hp'] > 600:
                resultados.append(campeon)
            elif estilo == 'daño' and campeon['ataque'] > 55:
                resultados.append(campeon)
            elif estilo == 'velocidad' and campeon['velocidad'] > 0.7:
                resultados.append(campeon)
            elif estilo == 'mago' and campeon['mana'] > 400:
                resultados.append(campeon)
    
    resultados = sorted(resultados, key=lambda x: x['hp'], reverse=True)
    return resultados[:3]

def recomendar_con_puntaje(rol, estilo, dificultad_max, campeones):
    resultados = []
    
    for campeon in campeones:
        if rol not in campeon['tags']:
            continue
        
        if campeon['dificultad'] > dificultad_max:
            continue
        
        puntaje = 0
        
        if estilo == 'tanque':
            puntaje += campeon['hp'] * 0.5
            puntaje += campeon['armor'] * 2
            puntaje += campeon['defensa_info'] * 10
        elif estilo == 'daño físico':
            puntaje += campeon['ataque'] * 3
            puntaje += campeon['velocidad'] * 100
            puntaje += campeon['ataque_info'] * 10
        elif estilo == 'mago':
            puntaje += campeon['magia'] * 15
            puntaje += campeon['mana'] * 0.5
        elif estilo == 'movilidad':
            puntaje += campeon['movespeed'] * 0.8
            puntaje += campeon['velocidad'] * 150
        
        campeon['puntaje'] = round(puntaje, 2)
        resultados.append(campeon)
    
    resultados = sorted(resultados, key=lambda x: x['puntaje'], reverse=True)
    return resultados[:5]

if __name__ == "__main__":
    campeones = cargar_campeones()
    print(f"Total campeones cargados: {len(campeones)}")
    print(f"Primer campeón: {campeones[0]}")