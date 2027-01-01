"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01286'
SCENE='E01286'
ROW={'origin': 'E01286', 'entrance_id': '101286', 'model': 'Cite7', 'sx': '1.083888859', 'sy': '1.026110053', 'sz': '1.039655203', 'shell_width': '18.035910617', 'shell_depth': '10.646069282', 'ground_storey_height': '3.684761201', 'upper_storey_height': '3.191202265', 'storeys': '3', 'door_width': '2.449588822', 'door_height': '2.813593765', 'door_local_x': '0.000000000', 'threshold_x': '4236.342352295', 'threshold_z': '1600.555527649', 'outward_x': '0.434445256', 'outward_z': '-0.900698240'}
PROFILE=['Maison des mémoires de famille', 'Maison des mémoires de famille', 'occupants partagent souvenirs et lettres', 'mémoires_de_famille', 'souvenirs', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:memorybox:writingcase']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
