"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02471'
SCENE='E02471'
ROW={'origin': 'E02471', 'entrance_id': '102471', 'model': 'Cite7', 'sx': '1.313888923', 'sy': '1.067865610', 'sz': '1.067241380', 'shell_width': '21.863111682', 'shell_depth': '10.928551726', 'ground_storey_height': '3.834705406', 'upper_storey_height': '3.321062047', 'storeys': '3', 'door_width': '2.969388966', 'door_height': '2.928087503', 'door_local_x': '0.000000000', 'threshold_x': '3822.807397308', 'threshold_z': '1835.223905945', 'outward_x': '0.365526694', 'outward_z': '-0.930800857'}
PROFILE=['Atelier des carreaux de salles de lecture', 'Atelier des carreaux de salles de lecture', 'occupants partagent graphique et lettres', 'atelier_des_carreaux_de_salles_de_lecture', 'graphique', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:tilemodel:bookrest']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
