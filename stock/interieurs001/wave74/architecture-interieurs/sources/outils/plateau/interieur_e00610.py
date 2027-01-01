"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00610'
SCENE='E00610'
ROW={'origin': 'E00610', 'entrance_id': '100610', 'model': 'Cite3', 'sx': '0.967777789', 'sy': '1.018501639', 'sz': '1.003448297', 'shell_width': '16.103822415', 'shell_depth': '10.275310562', 'ground_storey_height': '3.657439387', 'upper_storey_height': '3.167540098', 'storeys': '3', 'door_width': '2.187177804', 'door_height': '2.792731495', 'door_local_x': '0.000000000', 'threshold_x': '2750.265469971', 'threshold_z': '1421.653388367', 'outward_x': '-0.520562627', 'outward_z': '-0.853823490'}
PROFILE=['Foyer des repas après les travaux de coiffure', 'Foyer des repas après les travaux de coiffure', 'occupants partagent effets et formes', 'foyer_des_repas_après_les_travaux_de_coiffure', 'effets', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:breadboard:comb']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
