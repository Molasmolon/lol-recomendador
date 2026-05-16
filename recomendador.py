import json


def cargar_campeones():
    with open('data/champions.json', 'r', encoding='utf-8') as f:
        datos = json.load(f)

    campeones = []
    for nombre, info in datos['data'].items():
        campeon = {
            'id': info['id'],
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
            'recurso': info['partype']
        }
        campeones.append(campeon)

    return campeones


def recomendar_con_puntaje(rol, estilo, dificultad_max, campeones):
    resultados = []

    for campeon in campeones:
        if rol not in campeon['tags']:
            continue

        if campeon['dificultad'] > dificultad_max:
            continue

        if estilo == 'tanque':
            puntaje = campeon['defensa_info']
        elif estilo == 'daño físico':
            puntaje = campeon['ataque_info']
        elif estilo == 'mago':
            puntaje = campeon['magia']
        elif estilo == 'movilidad':
            puntaje = campeon['movespeed']
        else:
            puntaje = 0

        campeon['puntaje'] = puntaje
        resultados.append(campeon)

    resultados = sorted(resultados, key=lambda x: x['puntaje'], reverse=True)
    return resultados[:5]


def recomendar_por_dos_roles(rol1, rol2, dificultad_max, campeones):
    stat_map = {
        'Tank': 'defensa_info',
        'Mage': 'magia',
        'Fighter': 'ataque_info',
        'Assassin': 'ataque_info',
        'Support': 'defensa_info',
        'Marksman': 'ataque_info'
    }

    ambos_roles = [
        c for c in campeones
        if rol1 in c['tags'] and rol2 in c['tags']
        and c['dificultad'] <= dificultad_max
    ]

    if not ambos_roles:
        return None

    stat1 = stat_map.get(rol1, 'ataque_info')
    stat2 = stat_map.get(rol2, 'magia')

    mas_rol1 = sorted(ambos_roles, key=lambda x: x[stat1], reverse=True)[:3]
    mas_rol2 = sorted(ambos_roles, key=lambda x: x[stat2], reverse=True)[:3]

    for c in ambos_roles:
        c['equilibrio'] = abs(c[stat1] - c[stat2])
    equilibrados = sorted(ambos_roles, key=lambda x: x['equilibrio'])[:3]

    return {
        'todos': ambos_roles,
        'mas_rol1': mas_rol1,
        'mas_rol2': mas_rol2,
        'equilibrados': equilibrados
    }


def recomendar_por_perfil(rol_principal, estilo_juego, campeones):
    stat_map = {
        'Tank': 'defensa_info',
        'Mage': 'magia',
        'Fighter': 'ataque_info',
        'Assassin': 'ataque_info',
        'Support': 'defensa_info',
        'Marksman': 'ataque_info'
    }

    stat_estilo = stat_map.get(estilo_juego, 'magia')
    stat_rol = stat_map.get(rol_principal, 'ataque_info')

    filtrados = [c for c in campeones if rol_principal in c['tags']]

    if not filtrados:
        return None, 0

    ordenados = sorted(filtrados, key=lambda x: x[stat_estilo], reverse=True)

    total = len(ordenados)
    aviso = total < 15

    if total >= 15:
        top5 = ordenados[:5]
        medio5 = ordenados[total//2 - 2 : total//2 + 3]
        bottom5 = ordenados[-5:]
    elif total >= 10:
        top5 = ordenados[:3]
        medio5 = ordenados[total//2 - 1 : total//2 + 2]
        bottom5 = ordenados[-3:]
    else:
        tercio = max(1, total // 3)
        top5 = ordenados[:tercio]
        medio5 = ordenados[tercio:tercio*2]
        bottom5 = ordenados[tercio*2:]

    return {
        'top': top5,
        'medio': medio5,
        'bottom': bottom5,
        'total': total,
        'stat_estilo': stat_estilo,
        'stat_rol': stat_rol
    }, aviso