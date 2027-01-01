"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04932'
SCENE='E04932'
ROW={'origin': 'E04932', 'entrance_id': '104932', 'model': 'Cite5', 'sx': '0.854444439', 'sy': '0.997105896', 'sz': '1.107758643', 'shell_width': '14.217955461', 'shell_depth': '11.343448501', 'ground_storey_height': '3.726184735', 'upper_storey_height': '3.100999338', 'storeys': '3', 'door_width': '1.931044432', 'door_height': '2.734064368', 'door_local_x': '0.000000000', 'threshold_x': '1102.038009338', 'threshold_z': '2300.597643127', 'outward_x': '0.614973608', 'outward_z': '-0.788547691'}
PROFILE=['Foyer des jardiniers de jardins de fête', 'Foyer des jardiniers de jardins de fête', 'occupants partagent herbier et lettres', 'foyer_des_jardiniers_de_jardins_de_fête', 'herbier', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:rake:ledgeropen']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
