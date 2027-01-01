"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02359'
SCENE='E02359'
ROW={'origin': 'E02359', 'entrance_id': '102359', 'model': 'Cite1', 'sx': '0.976111122', 'sy': '0.959124267', 'sz': '1.257758600', 'shell_width': '16.242489075', 'shell_depth': '12.879448061', 'ground_storey_height': '3.584247386', 'upper_storey_height': '2.982876471', 'storeys': '3', 'door_width': '2.206011136', 'door_height': '2.629918740', 'door_local_x': '0.000000000', 'threshold_x': '3135.931914978', 'threshold_z': '1816.970731812', 'outward_x': '0.624561384', 'outward_z': '-0.780975721'}
PROFILE=['Atelier des marques de potiers', 'Atelier des marques de potiers', 'occupants partagent formes et graphique', 'atelier_des_marques_de_potiers', 'formes', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:slate:tilemodel']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
