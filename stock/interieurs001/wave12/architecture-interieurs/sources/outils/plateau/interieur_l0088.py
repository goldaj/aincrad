"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0088'
SCENE='L0088'
ROW={'origin': 'L0088', 'entrance_id': '300088', 'model': 'Logette1', 'sx': '1.347229950', 'sy': '1.088799953', 'sz': '1.299001737', 'shell_width': '12.566960974', 'shell_depth': '8.188906953', 'ground_storey_height': '4.408551012', 'upper_storey_height': '3.605016646', 'storeys': '2', 'door_width': '2.486986488', 'door_height': '3.132477466', 'door_local_x': '-4.051120460', 'threshold_x': '2223.127186437', 'threshold_z': '4654.768983973', 'outward_x': '0.084547256', 'outward_z': '0.996419471'}
PROFILE=['Logette des petits instruments de carte', 'Logette des petits instruments de carte', 'amateur de cartographie', 'map_instruments', 'carte', 'réserve', 'boussoles', '3c5d4a', '6cbda4', '8a5b69', 'ade0d1', '756054', 'vie']
INDEX=7
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
