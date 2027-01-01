"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e03365'
SCENE='E03365'
ROW={'origin': 'E03365', 'entrance_id': '103365', 'model': 'Cite1', 'sx': '0.977777771', 'sy': '0.956449509', 'sz': '1.244827588', 'shell_width': '16.270222115', 'shell_depth': '12.747034498', 'ground_storey_height': '3.574251814', 'upper_storey_height': '2.974557972', 'storeys': '3', 'door_width': '2.209777763', 'door_height': '2.622584553', 'door_local_x': '0.000000000', 'threshold_x': '1389.955524292', 'threshold_z': '2019.495118408', 'outward_x': '-0.391373678', 'outward_z': '0.920231843'}
PROFILE=['Maison de la petite correspondance', 'Maison de la petite correspondance', 'foyer écrit lettres et prépare affaires de journée', 'petite_correspondance', 'lettres', 'effets', 'sacs', '63503c', 'a48764', '87697e', 'e9dfcf', '504033', 'lowcase:writingcase:memorybox']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
