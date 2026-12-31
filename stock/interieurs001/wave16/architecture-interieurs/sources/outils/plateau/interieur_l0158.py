"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10 import construire as build,lancer
CLE='l0158'
SCENE='L0158'
ROW={'origin': 'L0158', 'entrance_id': '300158', 'model': 'Logette4', 'sx': '1.383621454', 'sy': '1.023100019', 'sz': '1.229583383', 'shell_width': '12.906420925', 'shell_depth': '7.751293644', 'ground_storey_height': '4.142531975', 'upper_storey_height': '3.387484161', 'storeys': '3', 'door_width': '2.554165205', 'door_height': '2.943458753', 'door_local_x': '0.000000000', 'threshold_x': '3126.757726900', 'threshold_z': '3344.205323532', 'outward_x': '1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Foyer des repères du quartier', 'Foyer des repères du quartier', 'habitants classent marques et lettres', 'district_signs', 'graphique', 'effets', 'lettres', '6a5546', 'ac9674', '87697e', 'ded9ca', '554437', 'desk:gardenlabel:quillstand']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
