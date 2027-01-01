"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00665'
SCENE='E00665'
ROW={'origin': 'E00665', 'entrance_id': '100665', 'model': 'Cite8', 'sx': '1.233888893', 'sy': '1.002262950', 'sz': '0.898275846', 'shell_width': '20.531911176', 'shell_depth': '9.198344665', 'ground_storey_height': '3.837664835', 'upper_storey_height': '3.117037774', 'storeys': '2', 'door_width': '2.788588898', 'door_height': '2.748205009', 'door_local_x': '0.000000000', 'threshold_x': '1773.353195648', 'threshold_z': '1446.912036438', 'outward_x': '0.552955369', 'outward_z': '0.833210874'}
PROFILE=['Salle des jeux à jetons de bois teint', 'Salle des jeux à jetons de bois teint', 'occupants partagent jetons et graphique', 'salle_des_jeux_à_jetons_de_bois_teint', 'jetons', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:gameboard:pigmenttray']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
