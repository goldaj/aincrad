"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04967'
SCENE='E04967'
ROW={'origin': 'E04967', 'entrance_id': '104967', 'model': 'Cite5', 'sx': '0.748888887', 'sy': '1.051176190', 'sz': '1.255172390', 'shell_width': '12.461511074', 'shell_depth': '12.852965275', 'ground_storey_height': '3.928245423', 'upper_storey_height': '3.269157952', 'storeys': '3', 'door_width': '1.692488884', 'door_height': '2.882325114', 'door_local_x': '0.000000000', 'threshold_x': '1721.028421326', 'threshold_z': '2305.458672485', 'outward_x': '-0.652230699', 'outward_z': '-0.758020525'}
PROFILE=['Salle des journaux de veille', 'Salle des journaux de veille', 'occupants partagent lettres et formes', 'salle_des_journaux_de_veille', 'lettres', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:quillstand:ledgeropen']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
