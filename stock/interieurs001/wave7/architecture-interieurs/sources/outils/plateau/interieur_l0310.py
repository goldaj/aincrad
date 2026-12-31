"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0310'
SCENE='L0310'
ROW={'origin': 'L0310', 'entrance_id': '300310', 'model': 'Logette1', 'sx': '1.240563828', 'sy': '1.033900023', 'sz': '1.301569994', 'shell_width': '11.571979392', 'shell_depth': '8.205097240', 'ground_storey_height': '4.186261191', 'upper_storey_height': '3.423242975', 'storeys': '2', 'door_width': '2.290080827', 'door_height': '2.974530365', 'door_local_x': '-3.730375432', 'threshold_x': '3361.785363172', 'threshold_z': '3456.202940298', 'outward_x': '0.827766607', 'outward_z': '0.561072584'}
PROFILE=['Logette des croquis de tissu', 'Croquis de tissu', 'artisan des dessins de motifs sur textile', 'croquis_tissu', 'graphique', 'rangement', 'textile', '3d6357', '6cb8af', '906b9c', 'b6e3dd', '756f56', 'atelier']
INDEX=9
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
