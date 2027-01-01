"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02127'
SCENE='E02127'
ROW={'origin': 'E02127', 'entrance_id': '102127', 'model': 'Cite0', 'sx': '1.284444422', 'sy': '1.077873826', 'sz': '1.121551725', 'shell_width': '21.373155187', 'shell_depth': '11.484689660', 'ground_storey_height': '4.127178880', 'upper_storey_height': '3.352187599', 'storeys': '2', 'door_width': '2.902844394', 'door_height': '2.955530031', 'door_local_x': '0.000000000', 'threshold_x': '2746.918591614', 'threshold_z': '1773.705512390', 'outward_x': '-0.628913383', 'outward_z': '-0.777475374'}
PROFILE=['Atelier des flacons de table', 'Atelier des flacons de table', 'occupants partagent formes et graphique', 'atelier_des_flacons_de_table', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:bottle:breadboard']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
