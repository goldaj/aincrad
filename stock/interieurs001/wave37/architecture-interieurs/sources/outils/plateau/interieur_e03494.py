"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03494'
SCENE='E03494'
ROW={'origin': 'E03494', 'entrance_id': '103494', 'model': 'Cite0', 'sx': '1.130555610', 'sy': '1.015626788', 'sz': '1.169827627', 'shell_width': '18.812445352', 'shell_depth': '11.979034900', 'ground_storey_height': '3.888834972', 'upper_storey_height': '3.158599311', 'storeys': '2', 'door_width': '2.555055679', 'door_height': '2.784848653', 'door_local_x': '0.000000000', 'threshold_x': '4102.651855011', 'threshold_z': '2034.916611328', 'outward_x': '0.240736274', 'outward_z': '-0.970590566'}
PROFILE=['Cercle des étoffes à petits motifs', 'Cercle des étoffes à petits motifs', 'occupants partagent textile et graphique', 'cercle_des_étoffes_à_petits_motifs', 'textile', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:weavepanel:tilemodel']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
