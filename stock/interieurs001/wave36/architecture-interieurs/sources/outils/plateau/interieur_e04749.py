"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04749'
SCENE='E04749'
ROW={'origin': 'E04749', 'entrance_id': '104749', 'model': 'Cite6', 'sx': '0.786111136', 'sy': '1.034521461', 'sz': '1.221551738', 'shell_width': '13.080889310', 'shell_depth': '12.508689800', 'ground_storey_height': '4.170156007', 'upper_storey_height': '3.217361742', 'storeys': '2', 'door_width': '1.776611168', 'door_height': '2.836657845', 'door_local_x': '0.000000000', 'threshold_x': '3515.475514832', 'threshold_z': '2270.389262085', 'outward_x': '0.659608213', 'outward_z': '-0.751609610'}
PROFILE=['Salle des jeux et dessins', 'Salle des jeux et dessins', 'occupants partagent jetons et graphique', 'salle_des_jeux_et_dessins', 'jetons', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:top:tilemodel']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
