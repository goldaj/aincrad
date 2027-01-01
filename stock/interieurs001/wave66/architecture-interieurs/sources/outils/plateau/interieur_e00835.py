"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00835'
SCENE='E00835'
ROW={'origin': 'E00835', 'entrance_id': '100835', 'model': 'Cite3', 'sx': '0.959444429', 'sy': '0.935262382', 'sz': '0.942241354', 'shell_width': '15.965155302', 'shell_depth': '9.648551463', 'ground_storey_height': '3.358527214', 'upper_storey_height': '2.908666008', 'storeys': '3', 'door_width': '2.168344410', 'door_height': '2.564489452', 'door_local_x': '0.000000000', 'threshold_x': '3677.122803078', 'threshold_z': '1496.432032776', 'outward_x': '-0.132083389', 'outward_z': '0.991238608'}
PROFILE=['Atelier de jeux à toupies en bois', 'Atelier de jeux à toupies en bois', 'occupants partagent jetons et formes', 'atelier_de_jeux_à_toupies_en_bois', 'jetons', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:top:comb']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
