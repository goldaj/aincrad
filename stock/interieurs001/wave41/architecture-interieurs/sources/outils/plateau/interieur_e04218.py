"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04218'
SCENE='E04218'
ROW={'origin': 'E04218', 'entrance_id': '104218', 'model': 'Cite1', 'sx': '0.907222249', 'sy': '1.068516254', 'sz': '0.866379313', 'shell_width': '15.096178226', 'shell_depth': '8.871724160', 'ground_storey_height': '3.993045243', 'upper_storey_height': '3.323085551', 'storeys': '3', 'door_width': '2.050322283', 'door_height': '2.929871570', 'door_local_x': '0.000000000', 'threshold_x': '1264.550351257', 'threshold_z': '2191.111013794', 'outward_x': '-0.412468546', 'outward_z': '0.910971843'}
PROFILE=['Maison des intendants de linge', 'Maison des intendants de linge', 'occupants partagent formes et lettres', 'maison_des_intendants_de_linge', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:duster:writingcase']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
