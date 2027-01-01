"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03390'
SCENE='E03390'
ROW={'origin': 'E03390', 'entrance_id': '103390', 'model': 'Cite4', 'sx': '0.796666665', 'sy': '1.034994483', 'sz': '0.835344839', 'shell_width': '13.256533311', 'shell_depth': '8.553931149', 'ground_storey_height': '3.962993875', 'upper_storey_height': '3.218832842', 'storeys': '2', 'door_width': '1.800466664', 'door_height': '2.837954872', 'door_local_x': '0.000000000', 'threshold_x': '3410.728570709', 'threshold_z': '2015.063438721', 'outward_x': '-0.215417128', 'outward_z': '-0.976522125'}
PROFILE=['Maison des soigneurs de lanternes', 'Maison des soigneurs de lanternes', 'occupants partagent formes et lettres', 'maison_des_soigneurs_de_lanternes', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:candlestand:duster']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
