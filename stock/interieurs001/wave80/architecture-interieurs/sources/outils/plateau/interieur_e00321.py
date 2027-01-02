"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00321'
SCENE='E00321'
ROW={'origin': 'E00321', 'entrance_id': '100321', 'model': 'Cite9', 'sx': '1.401666655', 'sy': '0.946081519', 'sz': '0.955172418', 'shell_width': '23.323733133', 'shell_depth': '9.780965559', 'ground_storey_height': '3.535506637', 'upper_storey_height': '2.942313524', 'storeys': '3', 'door_width': '3.167766639', 'door_height': '2.594155525', 'door_local_x': '0.000000000', 'threshold_x': '2991.139116211', 'threshold_z': '1339.999555969', 'outward_x': '0.619368057', 'outward_z': '0.785100764'}
PROFILE=['Maison des jeux tournoyants près des plantes', 'Maison des jeux tournoyants près des plantes', 'occupants partagent jetons et herbier', 'maison_des_jeux_tournoyants_près_des_plantes', 'jetons', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:top:herbariumopen']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
