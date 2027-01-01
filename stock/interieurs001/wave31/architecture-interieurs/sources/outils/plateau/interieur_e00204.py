"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00204'
SCENE='E00204'
ROW={'origin': 'E00204', 'entrance_id': '100204', 'model': 'Cite0', 'sx': '1.359444425', 'sy': '1.039650202', 'sz': '1.034482768', 'shell_width': '22.621155224', 'shell_depth': '10.593103541', 'ground_storey_height': '3.980820623', 'upper_storey_height': '3.233312128', 'storeys': '2', 'door_width': '3.072344399', 'door_height': '2.850720853', 'door_local_x': '0.000000000', 'threshold_x': '2352.185262146', 'threshold_z': '1288.988616943', 'outward_x': '0.567412677', 'outward_z': '-0.823433576'}
PROFILE=['Maison des courriers de jardiniers', 'Maison des courriers de jardiniers', 'occupants partagent lettres et herbier', 'maison_des_courriers_de_jardiniers', 'lettres', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:writingcase:herbariumopen']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
