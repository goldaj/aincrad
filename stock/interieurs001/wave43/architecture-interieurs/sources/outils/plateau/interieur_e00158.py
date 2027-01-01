"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00158'
SCENE='E00158'
ROW={'origin': 'E00158', 'entrance_id': '100158', 'model': 'Cite4', 'sx': '1.097777807', 'sy': '1.043314457', 'sz': '0.831034462', 'shell_width': '18.267022703', 'shell_depth': '8.509792892', 'ground_storey_height': '3.994851056', 'upper_storey_height': '3.244707961', 'storeys': '2', 'door_width': '2.480977843', 'door_height': '2.860768241', 'door_local_x': '0.000000000', 'threshold_x': '2574.114361191', 'threshold_z': '1278.692085266', 'outward_x': '-0.273959220', 'outward_z': '0.961741309'}
PROFILE=['Maison des peseurs de matériaux', 'Maison des peseurs de matériaux', 'occupants partagent formes et lettres', 'maison_des_peseurs_de_matériaux', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:scale:measure']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
