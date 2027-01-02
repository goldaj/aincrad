"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02160'
SCENE='E02160'
ROW={'origin': 'E02160', 'entrance_id': '102160', 'model': 'Cite7', 'sx': '1.251111134', 'sy': '1.054243565', 'sz': '1.085344804', 'shell_width': '20.818489271', 'shell_depth': '11.113930794', 'ground_storey_height': '3.785788640', 'upper_storey_height': '3.278697486', 'storeys': '3', 'door_width': '2.827511163', 'door_height': '2.890735854', 'door_local_x': '0.000000000', 'threshold_x': '2715.879336243', 'threshold_z': '1788.860755920', 'outward_x': '0.656717379', 'outward_z': '0.754136781'}
PROFILE=['Bureau des notes de teinture de petits pigments', 'Bureau des notes de teinture de petits pigments', 'occupants partagent lettres et graphique', 'bureau_des_notes_de_teinture_de_petits_pigments', 'lettres', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:quillstand:pigmenttray']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
