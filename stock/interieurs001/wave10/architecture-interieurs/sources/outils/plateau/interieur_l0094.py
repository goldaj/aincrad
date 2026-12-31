"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0094'
SCENE='L0094'
ROW={'origin': 'L0094', 'entrance_id': '300094', 'model': 'Logette4', 'sx': '1.361184031', 'sy': '1.050999999', 'sz': '1.281301522', 'shell_width': '12.697124639', 'shell_depth': '8.077324793', 'ground_storey_height': '4.255498996', 'upper_storey_height': '3.479860997', 'storeys': '3', 'door_width': '2.512745721', 'door_height': '3.023726997', 'door_local_x': '0.000000000', 'threshold_x': '2350.351925024', 'threshold_z': '3802.894725704', 'outward_x': '0.608346320', 'outward_z': '-0.793671692'}
PROFILE=['Logette des apprentis cartographes', 'Apprentis cartographes', 'amis qui étudient les itinéraires', 'mapstand', 'carte', 'cartes', 'boussoles', '696549', 'abad6c', '646e91', 'dfe3b6', '735475', 'vie']
INDEX=2
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
