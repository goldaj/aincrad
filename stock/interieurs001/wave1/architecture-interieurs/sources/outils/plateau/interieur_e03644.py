"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e03644'
SCENE='E03644'
ROW={'origin': 'E03644', 'entrance_id': '103644', 'model': 'Rue4', 'sx': '1.268333291', 'sy': '1.141008377', 'sz': '1.098275901', 'shell_width': '21.105065962', 'shell_depth': '11.246345228', 'ground_storey_height': '4.512688131', 'upper_storey_height': '3.548536053', 'storeys': '2', 'door_width': '2.356563255', 'door_height': '3.045351358', 'door_local_x': '0.000000000', 'threshold_x': '2273.815085907', 'threshold_z': '2085.414319458', 'outward_x': '-0.228520785', 'outward_z': '0.973539034'}
PROFILE=['Les recueils de voyages', 'Recueils de voyages', 'libraire des itinéraires et carnets', 'archives', 'dossiers', 'rangement', 'plans', '5f503a', 'a58e6b', '4b656e', 'e4d9b8', '7b5551', 'axes']
INDEX=14
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
