"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01031'
SCENE='E01031'
ROW={'origin': 'E01031', 'entrance_id': '101031', 'model': 'Cite7', 'sx': '0.899444481', 'sy': '1.115409374', 'sz': '1.219827620', 'shell_width': '14.966756164', 'shell_depth': '12.491034829', 'ground_storey_height': '4.005435063', 'upper_storey_height': '3.468923154', 'storeys': '3', 'door_width': '2.032744527', 'door_height': '3.058452504', 'door_local_x': '0.000000000', 'threshold_x': '2531.292422180', 'threshold_z': '1536.518887329', 'outward_x': '0.560783515', 'outward_z': '-0.827962469'}
PROFILE=['Maison des vérificateurs de maquettes de ponts', 'Maison des vérificateurs de maquettes de ponts', 'occupants partagent formes et carte', 'maison_des_vérificateurs_de_maquettes_de_ponts', 'formes', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:bridge:scale']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
