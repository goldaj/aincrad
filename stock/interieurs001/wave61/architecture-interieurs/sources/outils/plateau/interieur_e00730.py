"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00730'
SCENE='E00730'
ROW={'origin': 'E00730', 'entrance_id': '100730', 'model': 'Cite9', 'sx': '1.401666628', 'sy': '1.055938363', 'sz': '1.262068930', 'shell_width': '23.323732693', 'shell_depth': '12.923585842', 'ground_storey_height': '3.946041663', 'upper_storey_height': '3.283968309', 'storeys': '3', 'door_width': '3.167766580', 'door_height': '2.895382992', 'door_local_x': '0.000000000', 'threshold_x': '1781.339994507', 'threshold_z': '1467.617082520', 'outward_x': '0.594261443', 'outward_z': '0.804271930'}
PROFILE=['Salle des jeux à jetons de bois verni', 'Salle des jeux à jetons de bois verni', 'occupants partagent jetons et graphique', 'salle_des_jeux_à_jetons_de_bois_verni', 'jetons', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:gameboard:slate']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
