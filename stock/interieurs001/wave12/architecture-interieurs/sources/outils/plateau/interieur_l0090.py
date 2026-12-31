"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0090'
SCENE='L0090'
ROW={'origin': 'L0090', 'entrance_id': '300090', 'model': 'Logette5', 'sx': '1.356147304', 'sy': '1.052600026', 'sz': '1.287136164', 'shell_width': '12.650142053', 'shell_depth': '8.114106378', 'ground_storey_height': '4.261977506', 'upper_storey_height': '3.485158687', 'storeys': '2', 'door_width': '2.503447923', 'door_height': '3.028330275', 'door_local_x': '4.077934944', 'threshold_x': '3346.968091919', 'threshold_z': '2536.101703999', 'outward_x': '0.674946600', 'outward_z': '-0.737866578'}
PROFILE=['Atelier des anneaux de décoration', 'Atelier des anneaux de décoration', 'artisan d’anneaux et couronnes inertes', 'ornamental_rings', 'formes', 'réserve', 'cordes', '41665b', '5ea6a4', '956264', 'ade0df', '756954', 'vie']
INDEX=8
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
