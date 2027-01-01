"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01561'
SCENE='E01561'
ROW={'origin': 'E01561', 'entrance_id': '101561', 'model': 'Cite7', 'sx': '0.695000014', 'sy': '0.965424240', 'sz': '1.052586253', 'shell_width': '11.564800233', 'shell_depth': '10.778483234', 'ground_storey_height': '3.466838445', 'upper_storey_height': '3.002469385', 'storeys': '3', 'door_width': '1.570700032', 'door_height': '2.647193265', 'door_local_x': '0.000000000', 'threshold_x': '3378.639395599', 'threshold_z': '1670.873527222', 'outward_x': '0.155744886', 'outward_z': '0.987797312'}
PROFILE=['École des motifs de trame sur ardoise', 'École des motifs de trame sur ardoise', 'occupants partagent graphique et formes', 'école_des_motifs_de_trame_sur_ardoise', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:slate:loom']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
