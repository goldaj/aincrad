"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00678'
SCENE='E00678'
ROW={'origin': 'E00678', 'entrance_id': '100678', 'model': 'Cite4', 'sx': '0.986666664', 'sy': '1.018193364', 'sz': '1.216379302', 'shell_width': '16.418133291', 'shell_depth': '12.455724054', 'ground_storey_height': '3.898662391', 'upper_storey_height': '3.166581362', 'storeys': '2', 'door_width': '2.229866661', 'door_height': '2.791886204', 'door_local_x': '0.000000000', 'threshold_x': '1794.964757080', 'threshold_z': '1442.394442444', 'outward_x': '-0.607791706', 'outward_z': '-0.794096494'}
PROFILE=['Salle des jeux à jetons de terre peinte', 'Salle des jeux à jetons de terre peinte', 'occupants partagent jetons et graphique', 'salle_des_jeux_à_jetons_de_terre_peinte', 'jetons', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:gameboard:slate']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
