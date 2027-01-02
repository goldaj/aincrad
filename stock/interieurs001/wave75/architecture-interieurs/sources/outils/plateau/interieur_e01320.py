"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01320'
SCENE='E01320'
ROW={'origin': 'E01320', 'entrance_id': '101320', 'model': 'Cite1', 'sx': '0.827777752', 'sy': '1.118941784', 'sz': '0.914655163', 'shell_width': '13.774221800', 'shell_depth': '9.366068867', 'ground_storey_height': '4.181485446', 'upper_storey_height': '3.479908948', 'storeys': '3', 'door_width': '1.870777720', 'door_height': '3.068138371', 'door_local_x': '0.000000000', 'threshold_x': '2363.178261490', 'threshold_z': '1617.542485962', 'outward_x': '0.093587028', 'outward_z': '0.995611103'}
PROFILE=['Foyer des repas après les concours de toupie', 'Foyer des repas après les concours de toupie', 'occupants partagent effets et jetons', 'foyer_des_repas_après_les_concours_de_toupie', 'effets', 'effets', 'jetons', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:breadboard:top']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
