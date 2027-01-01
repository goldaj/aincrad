"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03396'
SCENE='E03396'
ROW={'origin': 'E03396', 'entrance_id': '103396', 'model': 'Cite9', 'sx': '1.322222248', 'sy': '1.101612210', 'sz': '0.924137931', 'shell_width': '22.001778201', 'shell_depth': '9.463172410', 'ground_storey_height': '4.116724830', 'upper_storey_height': '3.426013974', 'storeys': '3', 'door_width': '2.988222280', 'door_height': '3.020620681', 'door_local_x': '0.000000000', 'threshold_x': '1141.558151398', 'threshold_z': '2025.109985352', 'outward_x': '-0.095498281', 'outward_z': '0.995429595'}
PROFILE=['Foyer des fabricants de paniers de prés fleuris', 'Foyer des fabricants de paniers de prés fleuris', 'occupants partagent formes et herbier', 'foyer_des_fabricants_de_paniers_de_prés_fleuris', 'formes', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:braidframe:rake']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
