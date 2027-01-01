"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01623'
SCENE='E01623'
ROW={'origin': 'E01623', 'entrance_id': '101623', 'model': 'Cite6', 'sx': '1.157222251', 'sy': '1.031037211', 'sz': '1.178448240', 'shell_width': '19.256178258', 'shell_depth': '12.067309978', 'ground_storey_height': '4.156110999', 'upper_storey_height': '3.206525728', 'storeys': '2', 'door_width': '2.615322287', 'door_height': '2.827104034', 'door_local_x': '0.000000000', 'threshold_x': '3048.937768860', 'threshold_z': '1683.656947021', 'outward_x': '-0.510843035', 'outward_z': '0.859674004'}
PROFILE=['Cercle des ornements de jardin', 'Cercle des ornements de jardin', 'artisans préparent motifs de terre et feuilles séchées', 'ornements_jardin', 'formes', 'effets', 'herbier', '574b41', '988776', '8a815f', 'e8e0d2', '463b33', 'lowcase:tilemodel:herbariumopen']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
