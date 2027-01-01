"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01152'
SCENE='E01152'
ROW={'origin': 'E01152', 'entrance_id': '101152', 'model': 'Cite11', 'sx': '1.423333303', 'sy': '1.062388539', 'sz': '1.085344849', 'shell_width': '23.684266163', 'shell_depth': '11.113931254', 'ground_storey_height': '3.815037245', 'upper_storey_height': '3.304028357', 'storeys': '3', 'door_width': '3.216733265', 'door_height': '2.913069375', 'door_local_x': '0.000000000', 'threshold_x': '4026.302800293', 'threshold_z': '1567.670168152', 'outward_x': '0.488164354', 'outward_z': '-0.872751719'}
PROFILE=['Atelier des modèles de porches', 'Atelier des modèles de porches', 'occupants partagent formes et graphique', 'atelier_des_modèles_de_porches', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'counter:modelarch:tilemodel']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
