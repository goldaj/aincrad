"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02083'
SCENE='E02083'
ROW={'origin': 'E02083', 'entrance_id': '102083', 'model': 'Cite7', 'sx': '0.905555566', 'sy': '1.096831083', 'sz': '0.858620685', 'shell_width': '15.068444612', 'shell_depth': '8.792275815', 'ground_storey_height': '3.938720420', 'upper_storey_height': '3.411144669', 'storeys': '3', 'door_width': '2.046555578', 'door_height': '3.007510830', 'door_local_x': '0.000000000', 'threshold_x': '3241.755894165', 'threshold_z': '1766.169605408', 'outward_x': '-0.237516352', 'outward_z': '-0.971383540'}
PROFILE=['Maison des jeux aux petites balances', 'Maison des jeux aux petites balances', 'occupants partagent jetons et formes', 'maison_des_jeux_aux_petites_balances', 'jetons', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:gameboard:scale']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
