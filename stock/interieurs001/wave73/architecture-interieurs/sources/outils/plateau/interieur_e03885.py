"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03885'
SCENE='E03885'
ROW={'origin': 'E03885', 'entrance_id': '103885', 'model': 'Cite3', 'sx': '1.120000021', 'sy': '1.143370152', 'sz': '0.976724129', 'shell_width': '18.636800355', 'shell_depth': '10.001655084', 'ground_storey_height': '4.105842214', 'upper_storey_height': '3.555881171', 'storeys': '3', 'door_width': '2.531200048', 'door_height': '3.135120955', 'door_local_x': '0.000000000', 'threshold_x': '2599.599215088', 'threshold_z': '2124.032826538', 'outward_x': '-0.634055945', 'outward_z': '-0.773287177'}
PROFILE=['Atelier des peignes de correspondants', 'Atelier des peignes de correspondants', 'occupants partagent formes et lettres', 'atelier_des_peignes_de_correspondants', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:comb:quillstand']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
