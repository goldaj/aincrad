"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04752'
SCENE='E04752'
ROW={'origin': 'E04752', 'entrance_id': '104752', 'model': 'Cite0', 'sx': '1.270555576', 'sy': '0.917550623', 'sz': '0.896551742', 'shell_width': '21.142044788', 'shell_depth': '9.180689842', 'ground_storey_height': '3.513301337', 'upper_storey_height': '2.853582439', 'storeys': '2', 'door_width': '2.871455602', 'door_height': '2.515923809', 'door_local_x': '0.000000000', 'threshold_x': '2799.224738464', 'threshold_z': '2271.601039429', 'outward_x': '-0.598044875', 'outward_z': '-0.801462618'}
PROFILE=['Cercle des maquettes de placettes', 'Cercle des maquettes de placettes', 'habitants imaginent petits aménagements civils', 'maquettes_placettes', 'maquette', 'effets', 'carte', '735741', 'b18b5f', '6f728a', 'e5dcc9', '59422f', 'lowcase:modelarch:routeboard']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
