"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00357'
SCENE='E00357'
ROW={'origin': 'E00357', 'entrance_id': '100357', 'model': 'Cite11', 'sx': '1.268888904', 'sy': '1.061292648', 'sz': '1.238793142', 'shell_width': '21.114311358', 'shell_depth': '12.685241776', 'ground_storey_height': '3.811101900', 'upper_storey_height': '3.300620136', 'storeys': '3', 'door_width': '2.867688922', 'door_height': '2.910064442', 'door_local_x': '0.000000000', 'threshold_x': '3062.067473450', 'threshold_z': '1343.951923218', 'outward_x': '-0.588491025', 'outward_z': '-0.808503750'}
PROFILE=['Foyer des repas après les leçons de tissage', 'Foyer des repas après les leçons de tissage', 'occupants partagent effets et formes', 'foyer_des_repas_après_les_leçons_de_tissage', 'effets', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:breadboard:shuttle']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
