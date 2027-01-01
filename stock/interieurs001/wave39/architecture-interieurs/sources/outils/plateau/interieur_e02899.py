"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02899'
SCENE='E02899'
ROW={'origin': 'E02899', 'entrance_id': '102899', 'model': 'Cite8', 'sx': '0.774444422', 'sy': '1.092479706', 'sz': '1.248275900', 'shell_width': '12.886755177', 'shell_depth': '12.782345216', 'ground_storey_height': '4.183104794', 'upper_storey_height': '3.397611885', 'storeys': '2', 'door_width': '1.750244393', 'door_height': '2.995579353', 'door_local_x': '0.000000000', 'threshold_x': '1260.574546051', 'threshold_z': '1914.020434570', 'outward_x': '0.060177482', 'outward_z': '-0.998187693'}
PROFILE=['Maison des intendants de salle', 'Maison des intendants de salle', 'occupants partagent lettres et formes', 'maison_des_intendants_de_salle', 'lettres', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:ledgeropen:breadboard']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
