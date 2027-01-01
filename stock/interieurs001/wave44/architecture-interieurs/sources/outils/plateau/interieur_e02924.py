"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02924'
SCENE='E02924'
ROW={'origin': 'E02924', 'entrance_id': '102924', 'model': 'Cite6', 'sx': '1.286666704', 'sy': '0.966317177', 'sz': '1.117241406', 'shell_width': '21.410133958', 'shell_depth': '11.440552000', 'ground_storey_height': '3.895224540', 'upper_storey_height': '3.005246420', 'storeys': '2', 'door_width': '2.907866752', 'door_height': '2.649641699', 'door_local_x': '0.000000000', 'threshold_x': '3143.852030029', 'threshold_z': '1931.261812439', 'outward_x': '-0.569566465', 'outward_z': '0.821945279'}
PROFILE=['Atelier des semences de serre', 'Atelier des semences de serre', 'occupants partagent herbier et formes', 'atelier_des_semences_de_serre', 'herbier', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:seedbox:bottle']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
