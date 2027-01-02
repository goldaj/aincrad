"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04246'
SCENE='E04246'
ROW={'origin': 'E04246', 'entrance_id': '104246', 'model': 'Cite1', 'sx': '1.186111125', 'sy': '0.940969527', 'sz': '1.120689640', 'shell_width': '19.736889120', 'shell_depth': '11.475861912', 'ground_storey_height': '3.516403122', 'upper_storey_height': '2.926415228', 'storeys': '3', 'door_width': '2.680611143', 'door_height': '2.580138442', 'door_local_x': '0.000000000', 'threshold_x': '3404.768787231', 'threshold_z': '2196.211015015', 'outward_x': '-0.631082039', 'outward_z': '0.775716095'}
PROFILE=["Maison des navettes et tables d'adresse", "Maison des navettes et tables d'adresse", 'occupants partagent formes et jetons', "maison_des_navettes_et_tables_d'adresse", 'formes', 'effets', 'jetons', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'steppedbench:shuttle:gameboard']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
