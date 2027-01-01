"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e00867'
SCENE='E00867'
ROW={'origin': 'E00867', 'entrance_id': '100867', 'model': 'Cite4', 'sx': '1.059999973', 'sy': '1.028295040', 'sz': '0.969827565', 'shell_width': '17.638399558', 'shell_depth': '9.931034266', 'ground_storey_height': '3.937341709', 'upper_storey_height': '3.197997575', 'storeys': '2', 'door_width': '2.395599940', 'door_height': '2.819585000', 'door_local_x': '0.000000000', 'threshold_x': '2764.849700775', 'threshold_z': '1494.678616943', 'outward_x': '-0.451189094', 'outward_z': '-0.892428373'}
PROFILE=['Maison des tables de jeux tranquilles', 'Maison des tables de jeux tranquilles', 'familles jouent avec jetons de bois sans pari', 'jeux_tranquilles', 'jetons', 'effets', 'pions', '6a5546', 'ac9674', '6d795e', 'e8e0d2', '554437', 'pairedplinth:beadtray:top']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
