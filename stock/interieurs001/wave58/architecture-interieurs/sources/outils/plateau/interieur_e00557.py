"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00557'
SCENE='E00557'
ROW={'origin': 'E00557', 'entrance_id': '100557', 'model': 'Cite3', 'sx': '1.347222194', 'sy': '0.937695861', 'sz': '1.255172473', 'shell_width': '22.417777301', 'shell_depth': '12.852966128', 'ground_storey_height': '3.367265836', 'upper_storey_height': '2.916234127', 'storeys': '3', 'door_width': '3.044722157', 'door_height': '2.571162050', 'door_local_x': '0.000000000', 'threshold_x': '3464.779854126', 'threshold_z': '1404.561375122', 'outward_x': '0.515038074', 'outward_z': '-0.857167302'}
PROFILE=['Cercle des lecteurs de contes de jeu', 'Cercle des lecteurs de contes de jeu', 'occupants partagent lettres et jetons', 'cercle_des_lecteurs_de_contes_de_jeu', 'lettres', 'effets', 'jetons', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:bookrest:gameboard']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
