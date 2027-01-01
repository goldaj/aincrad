"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00373'
SCENE='E00373'
ROW={'origin': 'E00373', 'entrance_id': '100373', 'model': 'Cite3', 'sx': '0.928333320', 'sy': '1.012880802', 'sz': '1.215517232', 'shell_width': '15.447466448', 'shell_depth': '12.446896460', 'ground_storey_height': '3.637254961', 'upper_storey_height': '3.150059295', 'storeys': '3', 'door_width': '2.098033304', 'door_height': '2.777319160', 'door_local_x': '0.000000000', 'threshold_x': '2997.753844910', 'threshold_z': '1348.999260254', 'outward_x': '-0.584249659', 'outward_z': '-0.811573987'}
PROFILE=['Maison des jardiniers de cour', 'Maison des jardiniers de cour', 'occupants partagent herbier et formes', 'maison_des_jardiniers_de_cour', 'herbier', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:rake:planter']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
