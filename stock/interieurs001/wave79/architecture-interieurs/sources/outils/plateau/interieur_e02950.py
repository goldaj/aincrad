"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02950'
SCENE='E02950'
ROW={'origin': 'E02950', 'entrance_id': '102950', 'model': 'Cite3', 'sx': '0.812777804', 'sy': '1.081243396', 'sz': '0.982758598', 'shell_width': '13.524622660', 'shell_depth': '10.063448048', 'ground_storey_height': '3.882745034', 'upper_storey_height': '3.362666961', 'storeys': '3', 'door_width': '1.836877837', 'door_height': '2.964769391', 'door_local_x': '0.000000000', 'threshold_x': '1095.873741112', 'threshold_z': '1934.937246399', 'outward_x': '-0.098625042', 'outward_z': '0.995124666'}
PROFILE=['Bureau des notes de couleurs de pigment', 'Bureau des notes de couleurs de pigment', 'occupants partagent lettres et graphique', 'bureau_des_notes_de_couleurs_de_pigment', 'lettres', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:quillstand:pigmenttray']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
