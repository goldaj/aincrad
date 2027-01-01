"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01741'
SCENE='E01741'
ROW={'origin': 'E01741', 'entrance_id': '101741', 'model': 'Cite10', 'sx': '1.054444427', 'sy': '1.031905174', 'sz': '0.912068952', 'shell_width': '17.545955261', 'shell_depth': '9.339586064', 'ground_storey_height': '4.159609757', 'upper_storey_height': '3.209225092', 'storeys': '2', 'door_width': '2.383044404', 'door_height': '2.829483988', 'door_local_x': '0.000000000', 'threshold_x': '3027.699218140', 'threshold_z': '1703.941011353', 'outward_x': '-0.539799632', 'outward_z': '0.841793536'}
PROFILE=['Salle des esquisses de panneaux', 'Salle des esquisses de panneaux', 'occupants partagent graphique et lettres', 'salle_des_esquisses_de_panneaux', 'graphique', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:slate:quillstand']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
