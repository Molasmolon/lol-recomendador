import requests
import json

url = "https://ddragon.leagueoflegends.com/cdn/14.1.1/data/es_MX/champion.json"
respuesta = requests.get(url)
datos = respuesta.json()

with open('data/champions.json', 'w', encoding='utf-8') as f:
    json.dump(datos, f, ensure_ascii=False, indent=2)

print(f"Campeones descargados: {len(datos['data'])}")