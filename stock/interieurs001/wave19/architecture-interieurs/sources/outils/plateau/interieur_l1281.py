"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l1281'
SCENE='L1281'
ROW={'origin': 'L1281', 'entrance_id': '301281', 'model': 'Logette4', 'sx': '1.588611841', 'sy': '1.048900008', 'sz': '1.456272483', 'shell_width': '14.818571255', 'shell_depth': '9.180341732', 'ground_storey_height': '4.246996133', 'upper_storey_height': '3.472907927', 'storeys': '3', 'door_width': '2.932577459', 'door_height': '3.017685324', 'door_local_x': '0.000000000', 'threshold_x': '2555.049721712', 'threshold_z': '3811.469972203', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Foyer des petits modèles de mobilier', 'Foyer des petits modèles de mobilier', 'jeune artisan compose maquettes et attaches', 'modeles_mobilier', 'maquette', 'effets', 'formes', '594739', '9b826b', '6d795e', 'e8e0d2', '44372c', 'pairedplinth:moulding:clasp']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
