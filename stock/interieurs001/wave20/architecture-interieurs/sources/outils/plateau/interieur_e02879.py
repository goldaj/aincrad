"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e02879'
SCENE='E02879'
ROW={'origin': 'E02879', 'entrance_id': '102879', 'model': 'Cite4', 'sx': '0.855555532', 'sy': '0.997183919', 'sz': '1.007758615', 'shell_width': '14.236444051', 'shell_depth': '10.319448218', 'ground_storey_height': '3.818217226', 'upper_storey_height': '3.101241988', 'storeys': '2', 'door_width': '1.933555502', 'door_height': '2.734278306', 'door_local_x': '0.000000000', 'threshold_x': '2986.603331566', 'threshold_z': '1922.770640259', 'outward_x': '0.085938598', 'outward_z': '0.996300435'}
PROFILE=['Salle de l apprentissage des maquettes', 'Salle de l apprentissage des maquettes', 'apprentis assemblent modèles de ponts civils', 'apprentissage_maquettes', 'maquette', 'effets', 'plans', '6a5546', 'ac9674', '6d795e', 'e8e0d2', '554437', 'steppedbench:bridge:measure']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
