"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e01123'
SCENE='E01123'
ROW={'origin': 'E01123', 'entrance_id': '101123', 'model': 'Cite5', 'sx': '1.134444442', 'sy': '1.049556971', 'sz': '0.867241362', 'shell_width': '18.877155514', 'shell_depth': '8.880551545', 'ground_storey_height': '3.922194399', 'upper_storey_height': '3.264122179', 'storeys': '3', 'door_width': '2.563844439', 'door_height': '2.877885213', 'door_local_x': '0.000000000', 'threshold_x': '3510.858781281', 'threshold_z': '1568.301291199', 'outward_x': '-0.572288989', 'outward_z': '0.820052018'}
PROFILE=['Salon des carnets de promenade', 'Carnets de promenade', "famille d'illustrateurs et d'amis voyageurs", 'carnets_escalier', 'manuscrit', 'réserve', 'carte', '76604a', 'b9a17c', '627a89', 'e3d8bd', '8f685a', 'cabinet']
INDEX=3
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
