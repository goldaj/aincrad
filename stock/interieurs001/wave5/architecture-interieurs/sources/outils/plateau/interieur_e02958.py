"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e02958'
SCENE='E02958'
ROW={'origin': 'E02958', 'entrance_id': '102958', 'model': 'Cite8', 'sx': '0.981111110', 'sy': '1.022071481', 'sz': '0.923275835', 'shell_width': '16.325688869', 'shell_depth': '9.454344550', 'ground_storey_height': '3.913511700', 'upper_storey_height': '3.178642305', 'storeys': '2', 'door_width': '2.217311108', 'door_height': '2.802520000', 'door_local_x': '0.000000000', 'threshold_x': '983.393140106', 'threshold_z': '1928.407597046', 'outward_x': '-0.538770799', 'outward_z': '-0.842452388'}
PROFILE=['Maison des petits outils de cuisine', 'Outils de cuisine', 'voisins qui exposent objets de cuisine inertes', 'cuisine_supports', 'pots', 'desserte', 'tasses', '75523c', 'c5a477', '7b8a5d', 'eadcbe', '9d6d50', 'axes']
INDEX=16
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
