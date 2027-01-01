"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04030'
SCENE='E04030'
ROW={'origin': 'E04030', 'entrance_id': '104030', 'model': 'Cite2', 'sx': '0.851111118', 'sy': '0.959588468', 'sz': '1.143103435', 'shell_width': '14.162489009', 'shell_depth': '11.705379172', 'ground_storey_height': '3.868101115', 'upper_storey_height': '2.984320136', 'storeys': '2', 'door_width': '1.923511127', 'door_height': '2.631191579', 'door_local_x': '0.000000000', 'threshold_x': '2397.128458862', 'threshold_z': '2160.568852539', 'outward_x': '-0.611941219', 'outward_z': '0.790903246'}
PROFILE=['Salle des petits dessins de voyage', 'Salle des petits dessins de voyage', 'occupants partagent carte et graphique', 'salle_des_petits_dessins_de_voyage', 'carte', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:routeboard:slate']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
