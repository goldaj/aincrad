"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01809'
SCENE='E01809'
ROW={'origin': 'E01809', 'entrance_id': '101809', 'model': 'Cite5', 'sx': '1.077222228', 'sy': '0.997039437', 'sz': '1.267241380', 'shell_width': '17.924977881', 'shell_depth': '12.976551726', 'ground_storey_height': '3.725936377', 'upper_storey_height': '3.100792650', 'storeys': '3', 'door_width': '2.434522236', 'door_height': '2.733882137', 'door_local_x': '0.000000000', 'threshold_x': '1781.586741943', 'threshold_z': '1707.062040405', 'outward_x': '-0.526065483', 'outward_z': '-0.850444065'}
PROFILE=['Maison des aides aux repas', 'Maison des aides aux repas', 'occupants partagent formes et lettres', 'maison_des_aides_aux_repas', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:breadboard:bottle']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
