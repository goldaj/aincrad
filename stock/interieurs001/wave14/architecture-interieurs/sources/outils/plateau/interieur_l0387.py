"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0387'
SCENE='L0387'
ROW={'origin': 'L0387', 'entrance_id': '300387', 'model': 'Logette0', 'sx': '1.238179275', 'sy': '1.011700034', 'sz': '1.238442298', 'shell_width': '11.549736281', 'shell_depth': '7.807140245', 'ground_storey_height': '4.096373438', 'upper_storey_height': '3.349738813', 'storeys': '3', 'door_width': '2.285678942', 'door_height': '2.910660998', 'door_local_x': '0.000000000', 'threshold_x': '2672.547630322', 'threshold_z': '3245.852585791', 'outward_x': '0.877983218', 'outward_z': '-0.478691412'}
PROFILE=['Logette des jouets de fête', 'Logette des jouets de fête', 'famille prépare jeux de bois inertes', 'party_toys', 'pions', 'effets', 'jetons', '52374d', 'a15a85', '567e65', 'e3b6d4', '516b73', 'vie']
INDEX=21
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
