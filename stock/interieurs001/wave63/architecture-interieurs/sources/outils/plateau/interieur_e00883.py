"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00883'
SCENE='E00883'
ROW={'origin': 'E00883', 'entrance_id': '100883', 'model': 'Cite3', 'sx': '1.141666675', 'sy': '1.057515740', 'sz': '0.922413797', 'shell_width': '18.997333469', 'shell_depth': '9.445517279', 'ground_storey_height': '3.797539024', 'upper_storey_height': '3.288873953', 'storeys': '3', 'door_width': '2.580166685', 'door_height': '2.899708160', 'door_local_x': '0.000000000', 'threshold_x': '3306.347244949', 'threshold_z': '1508.487012024', 'outward_x': '-0.104354885', 'outward_z': '0.994540124'}
PROFILE=['Maison des sonneurs des heures de halte de voyage', 'Maison des sonneurs des heures de halte de voyage', 'occupants partagent formes et carte', 'maison_des_sonneurs_des_heures_de_halte_de_voyage', 'formes', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:bell:routeboard']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
