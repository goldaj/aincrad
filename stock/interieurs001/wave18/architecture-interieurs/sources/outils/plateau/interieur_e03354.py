"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e03354'
SCENE='E03354'
ROW={'origin': 'E03354', 'entrance_id': '103354', 'model': 'Cite5', 'sx': '1.081666710', 'sy': '1.030269027', 'sz': '0.842241362', 'shell_width': '17.998934050', 'shell_depth': '8.624551548', 'ground_storey_height': '3.850115353', 'upper_storey_height': '3.204136673', 'storeys': '3', 'door_width': '2.444566764', 'door_height': '2.824997671', 'door_local_x': '0.000000000', 'threshold_x': '2136.920671158', 'threshold_z': '2007.118612061', 'outward_x': '0.262189158', 'outward_z': '-0.965016500'}
PROFILE=['Cercle des peintures de jardin', 'Cercle des peintures de jardin', 'habitants notent palettes et motifs végétaux', 'peintures_jardin', 'graphique', 'effets', 'herbier', '63503c', 'a48764', '8b6656', 'ded9ca', '504033', 'framed:pigmenttray:planter']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
