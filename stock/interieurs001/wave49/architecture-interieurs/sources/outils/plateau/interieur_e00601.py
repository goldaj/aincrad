"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00601'
SCENE='E00601'
ROW={'origin': 'E00601', 'entrance_id': '100601', 'model': 'Cite9', 'sx': '1.072777768', 'sy': '1.019331694', 'sz': '0.906896556', 'shell_width': '17.851022061', 'shell_depth': '9.286620731', 'ground_storey_height': '3.809242539', 'upper_storey_height': '3.170121567', 'storeys': '3', 'door_width': '2.424477756', 'door_height': '2.795007504', 'door_local_x': '0.000000000', 'threshold_x': '2668.895895233', 'threshold_z': '1420.105939331', 'outward_x': '-0.438057380', 'outward_z': '-0.898947013'}
PROFILE=['Salle des essais de jeu en équipe', 'Salle des essais de jeu en équipe', 'occupants partagent jetons et graphique', 'salle_des_essais_de_jeu_en_équipe', 'jetons', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:gameboard:routeboard']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
