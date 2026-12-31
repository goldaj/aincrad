"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e01381'
SCENE='E01381'
ROW={'origin': 'E01381', 'entrance_id': '101381', 'model': 'Cite7', 'sx': '0.934444427', 'sy': '0.977620006', 'sz': '1.248275883', 'shell_width': '15.549155271', 'shell_depth': '12.782345044', 'ground_storey_height': '3.510633440', 'upper_storey_height': '3.040398217', 'storeys': '3', 'door_width': '2.111844406', 'door_height': '2.680634055', 'door_local_x': '0.000000000', 'threshold_x': '1897.024029236', 'threshold_z': '1632.967542114', 'outward_x': '0.462213001', 'outward_z': '0.886768934'}
PROFILE=['Cercle des petites sculptures figuratives', 'Petites sculptures', 'amateurs de sculptures décoratives', 'sculptures_deck', 'pierres', 'bancs', 'formes', '65564c', 'b5a17e', '718281', 'e3dcd1', '9e745a', 'galerie']
INDEX=5
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
