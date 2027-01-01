"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04261'
SCENE='E04261'
ROW={'origin': 'E04261', 'entrance_id': '104261', 'model': 'Cite5', 'sx': '0.797222201', 'sy': '0.992639720', 'sz': '1.200862070', 'shell_width': '13.265777430', 'shell_depth': '12.296827600', 'ground_storey_height': '3.709494635', 'upper_storey_height': '3.087109531', 'storeys': '3', 'door_width': '1.801722175', 'door_height': '2.721818113', 'door_local_x': '0.000000000', 'threshold_x': '1540.457210083', 'threshold_z': '2200.582250366', 'outward_x': '-0.397308062', 'outward_z': '0.917685297'}
PROFILE=['Salle des moulures de plateaux de jeu', 'Salle des moulures de plateaux de jeu', 'occupants partagent formes et jetons', 'salle_des_moulures_de_plateaux_de_jeu', 'formes', 'effets', 'jetons', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:moulding:gameboard']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
