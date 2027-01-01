"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02460'
SCENE='E02460'
ROW={'origin': 'E02460', 'entrance_id': '102460', 'model': 'Cite6', 'sx': '1.038888915', 'sy': '1.040378094', 'sz': '1.106896532', 'shell_width': '17.287111554', 'shell_depth': '11.334620485', 'ground_storey_height': '4.193764096', 'upper_storey_height': '3.235575871', 'storeys': '2', 'door_width': '2.347888949', 'door_height': '2.852716733', 'door_local_x': '0.000000000', 'threshold_x': '2677.162024536', 'threshold_z': '1842.398912354', 'outward_x': '0.584391309', 'outward_z': '0.811471995'}
PROFILE=['Atelier des mesures de tissus', 'Atelier des mesures de tissus', 'occupants partagent formes et lettres', 'atelier_des_mesures_de_tissus', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:measure:writingcase']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
