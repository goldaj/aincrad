"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00462'
SCENE='E00462'
ROW={'origin': 'E00462', 'entrance_id': '100462', 'model': 'Cite7', 'sx': '1.203888887', 'sy': '1.050153255', 'sz': '1.250862054', 'shell_width': '20.032711087', 'shell_depth': '12.808827430', 'ground_storey_height': '3.771100340', 'upper_storey_height': '3.265976624', 'storeys': '3', 'door_width': '2.720788886', 'door_height': '2.879520226', 'door_local_x': '0.000000000', 'threshold_x': '2920.392302856', 'threshold_z': '1376.461350708', 'outward_x': '-0.552373556', 'outward_z': '-0.833596698'}
PROFILE=['Cercle des joueurs à jetons gravés', 'Cercle des joueurs à jetons gravés', 'occupants partagent jetons et graphique', 'cercle_des_joueurs_à_jetons_gravés', 'jetons', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:gameboard:slate']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
