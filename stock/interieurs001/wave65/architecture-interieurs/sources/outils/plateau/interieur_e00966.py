"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00966'
SCENE='E00966'
ROW={'origin': 'E00966', 'entrance_id': '100966', 'model': 'Cite8', 'sx': '1.141666653', 'sy': '1.066359162', 'sz': '1.144827550', 'shell_width': '18.997333112', 'shell_depth': '11.723034111', 'ground_storey_height': '4.083089233', 'upper_storey_height': '3.316376995', 'storeys': '2', 'door_width': '2.580166637', 'door_height': '2.923956823', 'door_local_x': '0.000000000', 'threshold_x': '2758.420725708', 'threshold_z': '1529.997929687', 'outward_x': '0.441975581', 'outward_z': '0.897027082'}
PROFILE=['Maison des sonneurs des heures de halte de printemps', 'Maison des sonneurs des heures de halte de printemps', 'occupants partagent formes et herbier', 'maison_des_sonneurs_des_heures_de_halte_de_printemps', 'formes', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:bell:planter']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
