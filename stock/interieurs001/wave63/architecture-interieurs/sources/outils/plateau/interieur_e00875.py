"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00875'
SCENE='E00875'
ROW={'origin': 'E00875', 'entrance_id': '100875', 'model': 'Cite7', 'sx': '1.319999973', 'sy': '0.959319532', 'sz': '1.090517218', 'shell_width': '21.964799554', 'shell_depth': '11.166896312', 'ground_storey_height': '3.444916439', 'upper_storey_height': '2.983483744', 'storeys': '3', 'door_width': '2.983199939', 'door_height': '2.630454157', 'door_local_x': '0.000000000', 'threshold_x': '1731.265893555', 'threshold_z': '1506.011697388', 'outward_x': '0.536563416', 'outward_z': '0.843860000'}
PROFILE=['Bureau des parcours des cours de marché', 'Bureau des parcours des cours de marché', 'occupants partagent carte et lettres', 'bureau_des_parcours_des_cours_de_marché', 'carte', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:routeboard:breadboard']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
