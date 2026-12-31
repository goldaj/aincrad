"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e01479'
SCENE='E01479'
ROW={'origin': 'E01479', 'entrance_id': '101479', 'model': 'Cite10', 'sx': '1.011666698', 'sy': '0.968746305', 'sz': '0.837068947', 'shell_width': '16.834133862', 'shell_depth': '8.571586017', 'ground_storey_height': '3.905016353', 'upper_storey_height': '3.012801007', 'storeys': '2', 'door_width': '2.286366738', 'door_height': '2.656302367', 'door_local_x': '0.000000000', 'threshold_x': '2250.996885719', 'threshold_z': '1653.203414612', 'outward_x': '0.101924455', 'outward_z': '0.994792142'}
PROFILE=['Le refuge des amateurs d’itinéraires', 'Itinéraires', 'voyageurs et guides qui étudient cartes fictives', 'itineraire_desk', 'carte', 'coffres', 'plans', '3e6144', '6aba87', '6f6799', 'afdec6', '756457', 'atelier']
INDEX=9
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
