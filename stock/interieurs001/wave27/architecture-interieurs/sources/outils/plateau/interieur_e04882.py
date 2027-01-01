"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04882'
SCENE='E04882'
ROW={'origin': 'E04882', 'entrance_id': '104882', 'model': 'Cite6', 'sx': '0.719444429', 'sy': '1.039113760', 'sz': '1.199137915', 'shell_width': '11.971555298', 'shell_depth': '12.279172254', 'ground_storey_height': '4.188667567', 'upper_storey_height': '3.231643794', 'storeys': '2', 'door_width': '1.625944409', 'door_height': '2.849249930', 'door_local_x': '0.000000000', 'threshold_x': '3326.233133545', 'threshold_z': '2301.389046326', 'outward_x': '-0.678672589', 'outward_z': '0.734440956'}
PROFILE=['Maison des jeux de figures et mesures', 'Maison des jeux de figures et mesures', 'occupants partagent jetons et plans', 'jeux_de_figures_et_mesures', 'jetons', 'effets', 'plans', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:gameboard:measure']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
