"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03981'
SCENE='E03981'
ROW={'origin': 'E03981', 'entrance_id': '103981', 'model': 'Cite1', 'sx': '0.830555558', 'sy': '0.933004141', 'sz': '0.894827567', 'shell_width': '13.820444486', 'shell_depth': '9.163034289', 'ground_storey_height': '3.486636474', 'upper_storey_height': '2.901642878', 'storeys': '3', 'door_width': '1.877055561', 'door_height': '2.558297354', 'door_local_x': '0.000000000', 'threshold_x': '2160.677119217', 'threshold_z': '2151.215494080', 'outward_x': '-0.203641758', 'outward_z': '0.979045471'}
PROFILE=['Cercle des carreaux de couleur', 'Cercle des carreaux de couleur', 'artisans classent échantillons décoratifs', 'carreaux_couleur', 'graphique', 'effets', 'formes', '594739', '9b826b', '65766c', 'e9dfcf', '44372c', 'steppedbench:tilemodel:pigmenttray']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
