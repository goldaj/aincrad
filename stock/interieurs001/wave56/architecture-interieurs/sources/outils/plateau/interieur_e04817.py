"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04817'
SCENE='E04817'
ROW={'origin': 'E04817', 'entrance_id': '104817', 'model': 'Cite8', 'sx': '0.791666657', 'sy': '1.046629190', 'sz': '0.924999977', 'shell_width': '13.173333177', 'shell_depth': '9.471999765', 'ground_storey_height': '4.007543170', 'upper_storey_height': '3.255016782', 'storeys': '2', 'door_width': '1.789166645', 'door_height': '2.869857240', 'door_local_x': '0.000000000', 'threshold_x': '2997.471707306', 'threshold_z': '2289.749578552', 'outward_x': '-0.246660744', 'outward_z': '0.969101892'}
PROFILE=['Maison des nettoyeurs de coffrets', 'Maison des nettoyeurs de coffrets', 'occupants partagent formes et lettres', 'maison_des_nettoyeurs_de_coffrets', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:duster:memorybox']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
