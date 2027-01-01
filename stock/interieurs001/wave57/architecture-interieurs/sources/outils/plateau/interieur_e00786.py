"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00786'
SCENE='E00786'
ROW={'origin': 'E00786', 'entrance_id': '100786', 'model': 'Cite11', 'sx': '1.059444475', 'sy': '1.073814869', 'sz': '0.921551704', 'shell_width': '17.629156064', 'shell_depth': '9.436689447', 'ground_storey_height': '3.856069194', 'upper_storey_height': '3.339564242', 'storeys': '3', 'door_width': '2.394344514', 'door_height': '2.944400371', 'door_local_x': '0.000000000', 'threshold_x': '2612.290556793', 'threshold_z': '1483.306830750', 'outward_x': '0.496064965', 'outward_z': '0.868285409'}
PROFILE=['Bureau des parcours des cours de jeu', 'Bureau des parcours des cours de jeu', 'occupants partagent carte et jetons', 'bureau_des_parcours_des_cours_de_jeu', 'carte', 'effets', 'jetons', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:routeboard:top']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
