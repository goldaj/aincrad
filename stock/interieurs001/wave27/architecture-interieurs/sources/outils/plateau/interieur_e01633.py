"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01633'
SCENE='E01633'
ROW={'origin': 'E01633', 'entrance_id': '101633', 'model': 'Cite9', 'sx': '0.931111131', 'sy': '0.957260013', 'sz': '0.851724125', 'shell_width': '15.493689224', 'shell_depth': '8.721655045', 'ground_storey_height': '3.577280667', 'upper_storey_height': '2.977078639', 'storeys': '3', 'door_width': '2.104311157', 'door_height': '2.624806955', 'door_local_x': '0.000000000', 'threshold_x': '1533.995801697', 'threshold_z': '1677.364385986', 'outward_x': '0.654872711', 'outward_z': '-0.755739196'}
PROFILE=['Cercle des dessinateurs de galeries civiles', 'Cercle des dessinateurs de galeries civiles', 'occupants partagent maquette et plans', 'dessinateurs_de_galeries_civiles', 'maquette', 'effets', 'plans', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:modelarch:slate']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
