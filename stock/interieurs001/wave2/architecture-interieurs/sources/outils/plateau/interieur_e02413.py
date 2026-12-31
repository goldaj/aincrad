"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e02413'
SCENE='E02413'
ROW={'origin': 'E02413', 'entrance_id': '102413', 'model': 'Cite6', 'sx': '1.041666686', 'sy': '1.034460187', 'sz': '1.052586165', 'shell_width': '17.333333658', 'shell_depth': '10.778482327', 'ground_storey_height': '4.169909014', 'upper_storey_height': '3.217171181', 'storeys': '2', 'door_width': '2.354166711', 'door_height': '2.836489833', 'door_local_x': '0.000000000', 'threshold_x': '2971.941568909', 'threshold_z': '1825.206425171', 'outward_x': '-0.114763768', 'outward_z': '-0.993392811'}
PROFILE=['Le refuge des conteurs à deux voix', 'Conteurs à deux voix', 'couple de conteurs et voisins', 'duo_scene', 'masques', 'banquettes', 'manuscrit', '5e3f40', 'b88663', '875868', 'e6cfaf', '626e5e', 'theatre']
INDEX=9
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
