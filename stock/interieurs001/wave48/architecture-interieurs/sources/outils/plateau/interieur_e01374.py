"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01374'
SCENE='E01374'
ROW={'origin': 'E01374', 'entrance_id': '101374', 'model': 'Cite3', 'sx': '1.117777784', 'sy': '0.967979848', 'sz': '1.082758609', 'shell_width': '18.599822327', 'shell_depth': '11.087448161', 'ground_storey_height': '3.476015636', 'upper_storey_height': '3.010417328', 'storeys': '3', 'door_width': '2.526177792', 'door_height': '2.654200744', 'door_local_x': '0.000000000', 'threshold_x': '3297.055491333', 'threshold_z': '1621.735160217', 'outward_x': '0.567412675', 'outward_z': '-0.823433577'}
PROFILE=["Salle des jeux d'adresse calme", "Salle des jeux d'adresse calme", 'occupants partagent jetons et graphique', "salle_des_jeux_d'adresse_calme", 'jetons', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:gameboard:tilemodel']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
