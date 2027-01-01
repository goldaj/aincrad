"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01456'
SCENE='E01456'
ROW={'origin': 'E01456', 'entrance_id': '101456', 'model': 'Cite9', 'sx': '0.937777778', 'sy': '1.013813972', 'sz': '1.263793101', 'shell_width': '15.604622223', 'shell_depth': '12.941241357', 'ground_storey_height': '3.788622815', 'upper_storey_height': '3.152961454', 'storeys': '3', 'door_width': '2.119377778', 'door_height': '2.779877913', 'door_local_x': '0.000000000', 'threshold_x': '3106.291961670', 'threshold_z': '1639.085955811', 'outward_x': '0.502567346', 'outward_z': '-0.864538063'}
PROFILE=['Maison des sonneurs des heures de bibliothèque', 'Maison des sonneurs des heures de bibliothèque', 'occupants partagent formes et lettres', 'maison_des_sonneurs_des_heures_de_bibliothèque', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:bell:bookrest']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
