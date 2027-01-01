"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04682'
SCENE='E04682'
ROW={'origin': 'E04682', 'entrance_id': '104682', 'model': 'Cite10', 'sx': '1.226666620', 'sy': '0.988258719', 'sz': '1.133620688', 'shell_width': '20.411732557', 'shell_depth': '11.608275843', 'ground_storey_height': '3.983670898', 'upper_storey_height': '3.073484617', 'storeys': '2', 'door_width': '2.772266561', 'door_height': '2.709805409', 'door_local_x': '0.000000000', 'threshold_x': '1656.387322388', 'threshold_z': '2269.458955078', 'outward_x': '0.314820869', 'outward_z': '0.949151105'}
PROFILE=["Atelier des coffrets d'échantillons", "Atelier des coffrets d'échantillons", 'occupants partagent formes et graphique', "atelier_des_coffrets_d'échantillons", 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:memorybox:tilemodel']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
