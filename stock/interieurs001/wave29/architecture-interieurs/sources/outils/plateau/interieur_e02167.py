"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02167'
SCENE='E02167'
ROW={'origin': 'E02167', 'entrance_id': '102167', 'model': 'Cite11', 'sx': '1.077222215', 'sy': '1.088415146', 'sz': '0.943103462', 'shell_width': '17.924977658', 'shell_depth': '9.657379452', 'ground_storey_height': '3.908498789', 'upper_storey_height': '3.384971104', 'storeys': '3', 'door_width': '2.434522206', 'door_height': '2.984434330', 'door_local_x': '0.000000000', 'threshold_x': '2088.841687317', 'threshold_z': '1781.413097839', 'outward_x': '0.532580864', 'outward_z': '-0.846379125'}
PROFILE=['Salle des petites recettes illustrées', 'Salle des petites recettes illustrées', 'occupants partagent tasses et volumes', 'salle_des_petites_recettes_illustrées', 'tasses', 'effets', 'volumes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:breadboard:ledgeropen']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
