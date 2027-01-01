"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01328'
SCENE='E01328'
ROW={'origin': 'E01328', 'entrance_id': '101328', 'model': 'Cite11', 'sx': '1.413888943', 'sy': '1.088339925', 'sz': '1.032758644', 'shell_width': '23.527112007', 'shell_depth': '10.575448516', 'ground_storey_height': '3.908228670', 'upper_storey_height': '3.384737166', 'storeys': '3', 'door_width': '3.195389011', 'door_height': '2.984228074', 'door_local_x': '0.000000000', 'threshold_x': '3780.398549194', 'threshold_z': '1618.298102722', 'outward_x': '-0.590323934', 'outward_z': '0.807166434'}
PROFILE=['Maison des sonneurs des heures de lecture', 'Maison des sonneurs des heures de lecture', 'occupants partagent formes et lettres', 'maison_des_sonneurs_des_heures_de_lecture', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:bell:bookrest']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
