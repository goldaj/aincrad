"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01073'
SCENE='E01073'
ROW={'origin': 'E01073', 'entrance_id': '101073', 'model': 'Cite9', 'sx': '0.691666671', 'sy': '1.013122797', 'sz': '0.922413816', 'shell_width': '11.509333410', 'shell_depth': '9.445517476', 'ground_storey_height': '3.786039892', 'upper_storey_height': '3.150811899', 'storeys': '3', 'door_width': '1.563166677', 'door_height': '2.777982709', 'door_local_x': '0.000000000', 'threshold_x': '3454.171927643', 'threshold_z': '1555.364248047', 'outward_x': '-0.526807434', 'outward_z': '0.849984663'}
PROFILE=['Salle des assemblées de tisserands', 'Salle des assemblées de tisserands', 'occupants partagent formes et lettres', 'salle_des_assemblées_de_tisserands', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:loom:ledgeropen']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
