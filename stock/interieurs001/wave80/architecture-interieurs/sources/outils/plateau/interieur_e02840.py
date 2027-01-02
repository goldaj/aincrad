"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02840'
SCENE='E02840'
ROW={'origin': 'E02840', 'entrance_id': '102840', 'model': 'Cite3', 'sx': '1.274444409', 'sy': '1.105402589', 'sz': '1.051724160', 'shell_width': '21.206754969', 'shell_depth': '10.769655402', 'ground_storey_height': '3.969500697', 'upper_storey_height': '3.437802051', 'storeys': '3', 'door_width': '2.880244365', 'door_height': '3.031013899', 'door_local_x': '0.000000000', 'threshold_x': '4262.101836548', 'threshold_z': '1915.171234131', 'outward_x': '-0.410082223', 'outward_z': '0.912048557'}
PROFILE=['Salle des parties de jeux sur tapis carré', 'Salle des parties de jeux sur tapis carré', 'occupants partagent jetons et formes', 'salle_des_parties_de_jeux_sur_tapis_carré', 'jetons', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:gameboard:weavepanel']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
