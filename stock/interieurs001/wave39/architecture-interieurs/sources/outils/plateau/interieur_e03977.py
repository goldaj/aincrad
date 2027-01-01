"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03977'
SCENE='E03977'
ROW={'origin': 'E03977', 'entrance_id': '103977', 'model': 'Cite4', 'sx': '1.251111095', 'sy': '0.978740215', 'sz': '1.070689631', 'shell_width': '20.818488629', 'shell_depth': '10.963861823', 'ground_storey_height': '3.747596284', 'upper_storey_height': '3.043882070', 'storeys': '2', 'door_width': '2.827511076', 'door_height': '2.683705670', 'door_local_x': '0.000000000', 'threshold_x': '4391.220407104', 'threshold_z': '2151.132417603', 'outward_x': '-0.370233200', 'outward_z': '0.928938845'}
PROFILE=['Maison des petites réparations', 'Maison des petites réparations', 'occupants partagent formes et lettres', 'maison_des_petites_réparations', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:comb:duster']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
