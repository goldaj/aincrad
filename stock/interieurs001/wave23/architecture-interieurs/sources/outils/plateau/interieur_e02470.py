"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02470'
SCENE='E02470'
ROW={'origin': 'E02470', 'entrance_id': '102470', 'model': 'Cite10', 'sx': '0.759444459', 'sy': '0.951187253', 'sz': '0.963793102', 'shell_width': '12.637155800', 'shell_depth': '9.869241369', 'ground_storey_height': '3.834235817', 'upper_storey_height': '2.958192357', 'storeys': '2', 'door_width': '1.716344478', 'door_height': '2.608155448', 'door_local_x': '0.000000000', 'threshold_x': '4453.553949890', 'threshold_z': '1835.616468201', 'outward_x': '0.320943608', 'outward_z': '-0.947098306'}
PROFILE=['Cercle des trames décoratives', 'Cercle des trames décoratives', 'habitants composent tissus et motifs de bois', 'trames_decoratives', 'textile', 'effets', 'formes', '6a5546', 'ac9674', '927b64', 'e3dac6', '554437', 'framed:weavepanel:tilemodel']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
