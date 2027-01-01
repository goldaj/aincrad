"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e01955'
SCENE='E01955'
ROW={'origin': 'E01955', 'entrance_id': '101955', 'model': 'Cite9', 'sx': '1.329444406', 'sy': '1.002395988', 'sz': '0.834482756', 'shell_width': '22.121954918', 'shell_depth': '8.545103421', 'ground_storey_height': '3.745953805', 'upper_storey_height': '3.117451521', 'storeys': '3', 'door_width': '3.004544358', 'door_height': '2.748569798', 'door_local_x': '0.000000000', 'threshold_x': '1986.622055511', 'threshold_z': '1742.304600525', 'outward_x': '0.517728405', 'outward_z': '-0.855545030'}
PROFILE=['Maison des lectures aux enfants', 'Maison des lectures aux enfants', 'famille lit récits et conserve albums non canoniques', 'lectures_enfants', 'volumes', 'effets', 'lettres', '63503c', 'a48764', '87697e', 'e9dfcf', '504033', 'shelf:ledgeropen:memorybox']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
