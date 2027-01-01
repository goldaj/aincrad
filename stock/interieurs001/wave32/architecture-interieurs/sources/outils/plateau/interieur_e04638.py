"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04638'
SCENE='E04638'
ROW={'origin': 'E04638', 'entrance_id': '104638', 'model': 'Cite8', 'sx': '1.306111078', 'sy': '0.953275084', 'sz': '1.007758636', 'shell_width': '21.733688333', 'shell_depth': '10.319448428', 'ground_storey_height': '3.650090299', 'upper_storey_height': '2.964685513', 'storeys': '2', 'door_width': '2.951811036', 'door_height': '2.613880282', 'door_local_x': '0.000000000', 'threshold_x': '766.118304443', 'threshold_z': '2260.109835205', 'outward_x': '-0.614698296', 'outward_z': '0.788762325'}
PROFILE=['Salle des pots décorés', 'Salle des pots décorés', 'occupants partagent graphique et formes', 'salle_des_pots_décorés', 'graphique', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:bottle:pigmenttray']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
