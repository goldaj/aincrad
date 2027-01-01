"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02585'
SCENE='E02585'
ROW={'origin': 'E02585', 'entrance_id': '102585', 'model': 'Cite3', 'sx': '1.221666668', 'sy': '0.972477615', 'sz': '0.888793121', 'shell_width': '20.328533350', 'shell_depth': '9.101241558', 'ground_storey_height': '3.492167115', 'upper_storey_height': '3.024405382', 'storeys': '3', 'door_width': '2.760966669', 'door_height': '2.666533620', 'door_local_x': '0.000000000', 'threshold_x': '2958.119075165', 'threshold_z': '1858.825242310', 'outward_x': '-0.050767249', 'outward_z': '-0.998710512'}
PROFILE=['Foyer des organisateurs de veillées', 'Foyer des organisateurs de veillées', 'occupants partagent lettres et formes', 'foyer_des_organisateurs_de_veillées', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:bell:ledgeropen']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
