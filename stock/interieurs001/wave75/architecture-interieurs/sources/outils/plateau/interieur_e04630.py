"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04630'
SCENE='E04630'
ROW={'origin': 'E04630', 'entrance_id': '104630', 'model': 'Cite1', 'sx': '1.368333354', 'sy': '0.988117516', 'sz': '1.050000015', 'shell_width': '22.769067014', 'shell_depth': '10.752000155', 'ground_storey_height': '3.692595157', 'upper_storey_height': '3.073045475', 'storeys': '3', 'door_width': '3.092433381', 'door_height': '2.709418229', 'door_local_x': '0.000000000', 'threshold_x': '4846.322839355', 'threshold_z': '2251.051169739', 'outward_x': '-0.505431495', 'outward_z': '-0.862866736'}
PROFILE=['École des dessins de lumière', 'École des dessins de lumière', 'occupants partagent graphique et formes', 'école_des_dessins_de_lumière', 'graphique', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:slate:candlestand']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
