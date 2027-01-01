"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00886'
SCENE='E00886'
ROW={'origin': 'E00886', 'entrance_id': '100886', 'model': 'Cite8', 'sx': '0.716111085', 'sy': '0.981232762', 'sz': '1.000862040', 'shell_width': '11.916088450', 'shell_depth': '10.248827286', 'ground_storey_height': '3.757140247', 'upper_storey_height': '3.051633891', 'storeys': '2', 'door_width': '1.618411052', 'door_height': '2.690540234', 'door_local_x': '0.000000000', 'threshold_x': '3844.561557617', 'threshold_z': '1500.423860779', 'outward_x': '0.574005277', 'outward_z': '-0.818851599'}
PROFILE=['Salle des tournois de toupies peintes', 'Salle des tournois de toupies peintes', 'occupants partagent jetons et graphique', 'salle_des_tournois_de_toupies_peintes', 'jetons', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:top:pigmenttray']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
