"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01026'
SCENE='E01026'
ROW={'origin': 'E01026', 'entrance_id': '101026', 'model': 'Cite3', 'sx': '0.992777793', 'sy': '1.075359344', 'sz': '1.162931047', 'shell_width': '16.519822476', 'shell_depth': '11.908413921', 'ground_storey_height': '3.861615406', 'upper_storey_height': '3.344367561', 'storeys': '3', 'door_width': '2.243677812', 'door_height': '2.948635323', 'door_local_x': '0.000000000', 'threshold_x': '2049.825921936', 'threshold_z': '1545.075327148', 'outward_x': '-0.514589191', 'outward_z': '0.857436857'}
PROFILE=['Maison des gardiens de linges', 'Maison des gardiens de linges', 'occupants partagent formes et lettres', 'maison_des_gardiens_de_linges', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:weavepanel:comb']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
