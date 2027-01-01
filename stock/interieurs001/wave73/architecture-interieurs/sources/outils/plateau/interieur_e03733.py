"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03733'
SCENE='E03733'
ROW={'origin': 'E03733', 'entrance_id': '103733', 'model': 'Cite9', 'sx': '1.310555561', 'sy': '1.046017766', 'sz': '1.172413748', 'shell_width': '21.807644529', 'shell_depth': '12.005516779', 'ground_storey_height': '3.908968392', 'upper_storey_height': '3.253115252', 'storeys': '3', 'door_width': '2.961855567', 'door_height': '2.868180714', 'door_local_x': '0.000000000', 'threshold_x': '1233.295470276', 'threshold_z': '2093.197070312', 'outward_x': '0.435702442', 'outward_z': '-0.900090763'}
PROFILE=['Foyer des repas des arpenteurs de passerelles', 'Foyer des repas des arpenteurs de passerelles', 'occupants partagent effets et carte', 'foyer_des_repas_des_arpenteurs_de_passerelles', 'effets', 'effets', 'carte', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:breadboard:bridge']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
