"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02497'
SCENE='E02497'
ROW={'origin': 'E02497', 'entrance_id': '102497', 'model': 'Cite0', 'sx': '1.415555596', 'sy': '1.006052136', 'sz': '1.184482764', 'shell_width': '23.554845109', 'shell_depth': '12.129103505', 'ground_storey_height': '3.852173630', 'upper_storey_height': '3.128822144', 'storeys': '2', 'door_width': '3.199155646', 'door_height': '2.758594958', 'door_local_x': '0.000000000', 'threshold_x': '1100.129294128', 'threshold_z': '1851.432505188', 'outward_x': '0.555570232', 'outward_z': '0.831469613'}
PROFILE=['Atelier des petits motifs de broderie', 'Atelier des petits motifs de broderie', 'occupants partagent graphique et formes', 'atelier_des_petits_motifs_de_broderie', 'graphique', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:weavepanel:shuttle']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
