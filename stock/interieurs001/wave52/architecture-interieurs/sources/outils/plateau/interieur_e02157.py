"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02157'
SCENE='E02157'
ROW={'origin': 'E02157', 'entrance_id': '102157', 'model': 'Cite1', 'sx': '1.250555514', 'sy': '1.080113173', 'sz': '0.908620700', 'shell_width': '20.809243747', 'shell_depth': '9.304275971', 'ground_storey_height': '4.036382926', 'upper_storey_height': '3.359151967', 'storeys': '3', 'door_width': '2.826255461', 'door_height': '2.961670319', 'door_local_x': '0.000000000', 'threshold_x': '2571.790834656', 'threshold_z': '1787.540775146', 'outward_x': '0.582690494', 'outward_z': '0.812694154'}
PROFILE=['Maison des parfumeurs de linge', 'Maison des parfumeurs de linge', 'occupants partagent formes et herbier', 'maison_des_parfumeurs_de_linge', 'formes', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:bottle:herbariumopen']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
