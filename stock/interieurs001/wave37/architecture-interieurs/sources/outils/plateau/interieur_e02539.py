"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02539'
SCENE='E02539'
ROW={'origin': 'E02539', 'entrance_id': '102539', 'model': 'Cite7', 'sx': '0.934444451', 'sy': '1.023145437', 'sz': '0.862068948', 'shell_width': '15.549155666', 'shell_depth': '8.827586024', 'ground_storey_height': '3.674115265', 'upper_storey_height': '3.181982310', 'storeys': '3', 'door_width': '2.111844459', 'door_height': '2.805464789', 'door_local_x': '0.000000000', 'threshold_x': '2707.341703796', 'threshold_z': '1857.118345032', 'outward_x': '0.661966182', 'outward_z': '0.749533704'}
PROFILE=['Salle des pesées des teintures', 'Salle des pesées des teintures', 'occupants partagent graphique et formes', 'salle_des_pesées_des_teintures', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:scale:pigmenttray']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
