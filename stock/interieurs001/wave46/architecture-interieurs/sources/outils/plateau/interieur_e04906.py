"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04906'
SCENE='E04906'
ROW={'origin': 'E04906', 'entrance_id': '104906', 'model': 'Cite0', 'sx': '0.719999970', 'sy': '1.053884506', 'sz': '1.011206900', 'shell_width': '11.980799504', 'shell_depth': '10.354758655', 'ground_storey_height': '4.035323774', 'upper_storey_height': '3.277580814', 'storeys': '2', 'door_width': '1.627199933', 'door_height': '2.889751316', 'door_local_x': '0.000000000', 'threshold_x': '4911.371320190', 'threshold_z': '2304.949181824', 'outward_x': '0.627963064', 'outward_z': '0.778243143'}
PROFILE=['Atelier des marques de poterie', 'Atelier des marques de poterie', 'occupants partagent graphique et formes', 'atelier_des_marques_de_poterie', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:quillstand:tilemodel']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
