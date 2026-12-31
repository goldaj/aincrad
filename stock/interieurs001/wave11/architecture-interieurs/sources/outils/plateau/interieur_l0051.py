"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0051'
SCENE='L0051'
ROW={'origin': 'L0051', 'entrance_id': '300051', 'model': 'Logette5', 'sx': '1.345039537', 'sy': '1.098000050', 'sz': '1.328642264', 'shell_width': '12.546528806', 'shell_depth': '8.375760831', 'ground_storey_height': '4.445802201', 'upper_storey_height': '3.635478164', 'storeys': '2', 'door_width': '2.482942986', 'door_height': '3.158946143', 'door_local_x': '4.044533889', 'threshold_x': '2178.326692604', 'threshold_z': '3278.349426379', 'outward_x': '0.923879579', 'outward_z': '-0.382683319'}
PROFILE=['Logette des mesures de couture familiale', 'Logette des mesures de couture familiale', 'foyer de couturière de quartier', 'family_measure', 'textile', 'réserve', 'cordes', '5d503c', 'a39e5b', '4f6877', 'e3dcac', '6a5475', 'vie']
INDEX=1
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
