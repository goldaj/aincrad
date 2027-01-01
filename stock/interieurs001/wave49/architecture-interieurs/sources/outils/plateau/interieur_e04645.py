"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04645'
SCENE='E04645'
ROW={'origin': 'E04645', 'entrance_id': '104645', 'model': 'Cite9', 'sx': '0.745555549', 'sy': '1.105574250', 'sz': '0.981034491', 'shell_width': '12.406044339', 'shell_depth': '10.045793193', 'ground_storey_height': '4.131530973', 'upper_storey_height': '3.438335918', 'storeys': '3', 'door_width': '1.684955541', 'door_height': '3.031484594', 'door_local_x': '0.000000000', 'threshold_x': '3030.992057800', 'threshold_z': '2262.354921875', 'outward_x': '-0.304199320', 'outward_z': '0.952608405'}
PROFILE=['Cercle des sonneurs et lecteurs', 'Cercle des sonneurs et lecteurs', 'occupants partagent formes et lettres', 'cercle_des_sonneurs_et_lecteurs', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:bell:bookrest']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
