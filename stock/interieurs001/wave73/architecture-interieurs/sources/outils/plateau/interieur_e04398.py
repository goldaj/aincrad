"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04398'
SCENE='E04398'
ROW={'origin': 'E04398', 'entrance_id': '104398', 'model': 'Cite1', 'sx': '0.815555536', 'sy': '1.062449217', 'sz': '0.962931036', 'shell_width': '13.570844127', 'shell_depth': '9.860413805', 'ground_storey_height': '3.970372723', 'upper_storey_height': '3.304217064', 'storeys': '3', 'door_width': '1.843155512', 'door_height': '2.913235753', 'door_local_x': '0.000000000', 'threshold_x': '3408.652115784', 'threshold_z': '2222.324427490', 'outward_x': '-0.638499213', 'outward_z': '0.769622475'}
PROFILE=['Bureau des poids pour reliure et lettres', 'Bureau des poids pour reliure et lettres', 'occupants partagent formes et lettres', 'bureau_des_poids_pour_reliure_et_lettres', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:scale:bookrest']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
