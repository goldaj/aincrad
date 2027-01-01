"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00244'
SCENE='E00244'
ROW={'origin': 'E00244', 'entrance_id': '100244', 'model': 'Cite7', 'sx': '1.420000044', 'sy': '1.059105396', 'sz': '1.176724147', 'shell_width': '23.628800728', 'shell_depth': '12.049655270', 'ground_storey_height': '3.803247478', 'upper_storey_height': '3.293817782', 'storeys': '3', 'door_width': '3.209200099', 'door_height': '2.904066997', 'door_local_x': '0.000000000', 'threshold_x': '2675.854196320', 'threshold_z': '1314.691487427', 'outward_x': '-0.303035252', 'outward_z': '0.952979347'}
PROFILE=['Atelier des pesées des couleurs', 'Atelier des pesées des couleurs', 'occupants partagent graphique et formes', 'atelier_des_pesées_des_couleurs', 'graphique', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:scale:pigmenttray']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
