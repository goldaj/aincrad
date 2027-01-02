"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02406'
SCENE='E02406'
ROW={'origin': 'E02406', 'entrance_id': '102406', 'model': 'Cite7', 'sx': '1.242222187', 'sy': '1.036537886', 'sz': '1.145689645', 'shell_width': '20.670577200', 'shell_depth': '11.731861962', 'ground_storey_height': '3.722207547', 'upper_storey_height': '3.223632824', 'storeys': '3', 'door_width': '2.807422144', 'door_height': '2.842186882', 'door_local_x': '0.000000000', 'threshold_x': '4188.719880676', 'threshold_z': '1823.926842041', 'outward_x': '0.385261910', 'outward_z': '-0.922807272'}
PROFILE=['Maison des architectes de coffrets de voyage', 'Maison des architectes de coffrets de voyage', 'occupants partagent formes et effets', 'maison_des_architectes_de_coffrets_de_voyage', 'formes', 'effets', 'effets', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:modelarch:memorybox']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
