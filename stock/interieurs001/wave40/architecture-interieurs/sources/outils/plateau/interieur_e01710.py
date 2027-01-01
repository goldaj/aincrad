"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01710'
SCENE='E01710'
ROW={'origin': 'E01710', 'entrance_id': '101710', 'model': 'Cite1', 'sx': '1.131666656', 'sy': '1.091836691', 'sz': '0.864655185', 'shell_width': '18.830933155', 'shell_depth': '8.854069090', 'ground_storey_height': '4.080193714', 'upper_storey_height': '3.395612109', 'storeys': '3', 'door_width': '2.557566643', 'door_height': '2.993816206', 'door_local_x': '0.000000000', 'threshold_x': '1861.521074219', 'threshold_z': '1698.431329956', 'outward_x': '0.476851945', 'outward_z': '0.878983630'}
PROFILE=['Maison des semenciers de terrasses', 'Maison des semenciers de terrasses', 'occupants partagent herbier et formes', 'maison_des_semenciers_de_terrasses', 'herbier', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:planter:seedbox']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
