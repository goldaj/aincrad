"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02035'
SCENE='E02035'
ROW={'origin': 'E02035', 'entrance_id': '102035', 'model': 'Cite8', 'sx': '0.881111129', 'sy': '1.061177969', 'sz': '1.103448296', 'shell_width': '14.661689185', 'shell_depth': '11.299310556', 'ground_storey_height': '4.063250443', 'upper_storey_height': '3.300263484', 'storeys': '2', 'door_width': '1.991311151', 'door_height': '2.909749991', 'door_local_x': '0.000000000', 'threshold_x': '1289.814412231', 'threshold_z': '1767.051129150', 'outward_x': '-0.639975599', 'outward_z': '0.768395232'}
PROFILE=['Foyer des porteurs de repas des jardins', 'Foyer des porteurs de repas des jardins', 'occupants partagent formes et herbier', 'foyer_des_porteurs_de_repas_des_jardins', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:breadboard:rake']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
