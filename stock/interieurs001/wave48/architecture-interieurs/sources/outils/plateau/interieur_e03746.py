"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03746'
SCENE='E03746'
ROW={'origin': 'E03746', 'entrance_id': '103746', 'model': 'Cite1', 'sx': '1.197777781', 'sy': '1.084909201', 'sz': '0.834482730', 'shell_width': '19.931022270', 'shell_depth': '8.545103158', 'ground_storey_height': '4.054305683', 'upper_storey_height': '3.374067614', 'storeys': '3', 'door_width': '2.706977784', 'door_height': '2.974821028', 'door_local_x': '0.000000000', 'threshold_x': '1008.257036552', 'threshold_z': '2105.519565430', 'outward_x': '-0.077937100', 'outward_z': '0.996958278'}
PROFILE=['Maison des soigneurs de bibliothèque', 'Maison des soigneurs de bibliothèque', 'occupants partagent formes et lettres', 'maison_des_soigneurs_de_bibliothèque', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:duster:writingcase']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
