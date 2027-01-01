"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04251'
SCENE='E04251'
ROW={'origin': 'E04251', 'entrance_id': '104251', 'model': 'Cite7', 'sx': '1.299444443', 'sy': '1.115379930', 'sz': '1.161206907', 'shell_width': '21.622755538', 'shell_depth': '11.890758732', 'ground_storey_height': '4.005329327', 'upper_storey_height': '3.468831581', 'storeys': '3', 'door_width': '2.936744442', 'door_height': '3.058371767', 'door_local_x': '0.000000000', 'threshold_x': '2067.594712219', 'threshold_z': '2188.223767090', 'outward_x': '-0.512192753', 'outward_z': '-0.858870528'}
PROFILE=['Maison des agents de nettoyage', 'Maison des agents de nettoyage', 'occupants partagent formes et carte', 'maison_des_agents_de_nettoyage', 'formes', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:duster:routeboard']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
