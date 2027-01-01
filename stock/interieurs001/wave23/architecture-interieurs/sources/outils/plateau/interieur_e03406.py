"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03406'
SCENE='E03406'
ROW={'origin': 'E03406', 'entrance_id': '103406', 'model': 'Cite8', 'sx': '1.002777763', 'sy': '1.091344357', 'sz': '0.894827601', 'shell_width': '16.686221979', 'shell_depth': '9.163034637', 'ground_storey_height': '4.178757541', 'upper_storey_height': '3.394080949', 'storeys': '2', 'door_width': '2.266277745', 'door_height': '2.992466226', 'door_local_x': '0.000000000', 'threshold_x': '2013.714215088', 'threshold_z': '2018.783426208', 'outward_x': '-0.529475141', 'outward_z': '-0.848325454'}
PROFILE=['Cercle du fil et de l écriture', 'Cercle du fil et de l écriture', 'amis partagent trames textiles et carnets', 'fil_ecriture', 'textile', 'effets', 'lettres', '735741', 'b18b5f', '9a7567', 'e9dfcf', '59422f', 'framed:weavepanel:writingcase']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
