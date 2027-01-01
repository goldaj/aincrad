"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04143'
SCENE='E04143'
ROW={'origin': 'E04143', 'entrance_id': '104143', 'model': 'Cite1', 'sx': '1.040555560', 'sy': '1.045739293', 'sz': '1.204310381', 'shell_width': '17.314844513', 'shell_depth': '12.332138303', 'ground_storey_height': '3.907927738', 'upper_storey_height': '3.252249202', 'storeys': '3', 'door_width': '2.351655565', 'door_height': '2.867417142', 'door_local_x': '0.000000000', 'threshold_x': '813.599420776', 'threshold_z': '2169.395785217', 'outward_x': '0.614560615', 'outward_z': '-0.788869603'}
PROFILE=['Cabinet des peignes de collection botanique', 'Cabinet des peignes de collection botanique', 'occupants partagent formes et herbier', 'cabinet_des_peignes_de_collection_botanique', 'formes', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:comb:herbariumopen']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
