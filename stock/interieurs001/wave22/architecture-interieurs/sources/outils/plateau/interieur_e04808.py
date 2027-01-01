"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e04808'
SCENE='E04808'
ROW={'origin': 'E04808', 'entrance_id': '104808', 'model': 'Cite4', 'sx': '0.971666658', 'sy': '1.014444232', 'sz': '1.075862118', 'shell_width': '16.168533195', 'shell_depth': '11.016828086', 'ground_storey_height': '3.884306964', 'upper_storey_height': '3.154921561', 'storeys': '2', 'door_width': '2.195966648', 'door_height': '2.781606084', 'door_local_x': '0.000000000', 'threshold_x': '2930.580386505', 'threshold_z': '2288.796470337', 'outward_x': '-0.321274201', 'outward_z': '0.946986213'}
PROFILE=['Maison des souvenirs écrits', 'Maison des souvenirs écrits', 'famille classe lettres et objets de mémoire', 'souvenirs_ecrits', 'souvenirs', 'effets', 'lettres', '735741', 'b18b5f', '627e78', 'ded9ca', '59422f', 'lowcase:writingcase:ledgeropen']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
