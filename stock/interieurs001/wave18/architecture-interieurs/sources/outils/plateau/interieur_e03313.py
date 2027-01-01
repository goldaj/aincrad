"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e03313'
SCENE='E03313'
ROW={'origin': 'E03313', 'entrance_id': '103313', 'model': 'Cite0', 'sx': '1.388333384', 'sy': '1.062963605', 'sz': '1.224137921', 'shell_width': '23.101867502', 'shell_depth': '12.535172311', 'ground_storey_height': '4.070087643', 'upper_storey_height': '3.305816811', 'storeys': '2', 'door_width': '3.137633447', 'door_height': '2.914646205', 'door_local_x': '0.000000000', 'threshold_x': '1185.374983673', 'threshold_z': '1995.703602295', 'outward_x': '0.059829042', 'outward_z': '-0.998208638'}
PROFILE=['Salle des courriers de guilde', 'Salle des courriers de guilde', 'petite association tient correspondance et registre', 'guilde_courrier', 'lettres', 'effets', 'volumes', '574b41', '988776', '627e78', 'e9dfcf', '463b33', 'chestdesk:quillstand:memorybox']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
