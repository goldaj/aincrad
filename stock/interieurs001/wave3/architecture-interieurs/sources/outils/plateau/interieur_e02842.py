"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e02842'
SCENE='E02842'
ROW={'origin': 'E02842', 'entrance_id': '102842', 'model': 'Cite10', 'sx': '1.398333367', 'sy': '0.935463190', 'sz': '1.205172375', 'shell_width': '23.268267226', 'shell_depth': '12.340965119', 'ground_storey_height': '3.770852119', 'upper_storey_height': '2.909290521', 'storeys': '2', 'door_width': '3.160233409', 'door_height': '2.565040067', 'door_local_x': '0.000000000', 'threshold_x': '3541.097516327', 'threshold_z': '1904.480708618', 'outward_x': '-0.212689323', 'outward_z': '-0.977119876'}
PROFILE=['Le cercle des récitants de chansons', 'Récitants', 'amateurs de récits chantés originaux', 'estrade_arc', 'manuscrit', 'bancs', 'pupitres', '5e3b40', 'b28b64', '765483', 'e6d8b9', '5d756a', 'theatre']
INDEX=13
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
