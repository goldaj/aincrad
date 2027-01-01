"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04339'
SCENE='E04339'
ROW={'origin': 'E04339', 'entrance_id': '104339', 'model': 'Cite0', 'sx': '0.807222196', 'sy': '1.050533295', 'sz': '1.013793113', 'shell_width': '13.432177349', 'shell_depth': '10.381241480', 'ground_storey_height': '4.022491985', 'upper_storey_height': '3.267158546', 'storeys': '2', 'door_width': '1.824322164', 'door_height': '2.880562294', 'door_local_x': '0.000000000', 'threshold_x': '3172.883287659', 'threshold_z': '2203.906891479', 'outward_x': '0.279996583', 'outward_z': '-0.960000997'}
PROFILE=['Maison des lectures et collations', 'Maison des lectures et collations', 'occupants partagent tasses et volumes', 'maison_des_lectures_et_collations', 'tasses', 'effets', 'volumes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:breadboard:ledgeropen']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
