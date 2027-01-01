"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01461'
SCENE='E01461'
ROW={'origin': 'E01461', 'entrance_id': '101461', 'model': 'Cite4', 'sx': '1.390555541', 'sy': '1.083685040', 'sz': '0.925862048', 'shell_width': '23.138844207', 'shell_depth': '9.480827368', 'ground_storey_height': '4.149430020', 'upper_storey_height': '3.370260476', 'storeys': '2', 'door_width': '3.142655523', 'door_height': '2.971464381', 'door_local_x': '0.000000000', 'threshold_x': '1985.156791687', 'threshold_z': '1641.420659790', 'outward_x': '0.549897775', 'outward_z': '-0.835231966'}
PROFILE=["Maison des sonneurs d'assemblée", "Maison des sonneurs d'assemblée", 'occupants partagent formes et lettres', "maison_des_sonneurs_d'assemblée", 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:bell:bookrest']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
