"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e01896'
SCENE='E01896'
ROW={'origin': 'E01896', 'entrance_id': '101896', 'model': 'Cite5', 'sx': '1.279444447', 'sy': '1.029090285', 'sz': '1.213793098', 'shell_width': '21.289955596', 'shell_depth': '12.429241321', 'ground_storey_height': '3.845710396', 'upper_storey_height': '3.200470787', 'storeys': '3', 'door_width': '2.891544450', 'door_height': '2.821765562', 'door_local_x': '0.000000000', 'threshold_x': '1303.407242126', 'threshold_z': '1725.789653320', 'outward_x': '0.670556119', 'outward_z': '-0.741858808'}
PROFILE=['Maison des collections de papiers', 'Collections de papiers', 'amateurs de papiers et motifs figuratifs', 'papier_panneau', 'lettres', 'bancs', 'textile', '705543', 'b99d7d', '855e6b', 'eee0c7', '586d68', 'cabinet']
INDEX=6
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
