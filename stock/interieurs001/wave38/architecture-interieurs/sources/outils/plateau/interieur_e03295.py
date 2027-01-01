"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03295'
SCENE='E03295'
ROW={'origin': 'E03295', 'entrance_id': '103295', 'model': 'Cite5', 'sx': '0.708888867', 'sy': '0.930358171', 'sz': '1.198275879', 'shell_width': '11.795910743', 'shell_depth': '12.270345005', 'ground_storey_height': '3.476748487', 'upper_storey_height': '2.893413913', 'storeys': '3', 'door_width': '1.602088839', 'door_height': '2.551042106', 'door_local_x': '0.000000000', 'threshold_x': '4688.776865234', 'threshold_z': '1993.551315308', 'outward_x': '-0.478078800', 'outward_z': '-0.878316948'}
PROFILE=['Salle des notes de menuiserie', 'Salle des notes de menuiserie', 'occupants partagent volumes et formes', 'salle_des_notes_de_menuiserie', 'volumes', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:ledgeropen:moulding']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
