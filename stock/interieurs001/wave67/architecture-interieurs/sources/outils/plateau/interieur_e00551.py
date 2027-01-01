"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00551'
SCENE='E00551'
ROW={'origin': 'E00551', 'entrance_id': '100551', 'model': 'Cite7', 'sx': '1.104444386', 'sy': '1.133251071', 'sz': '0.876724156', 'shell_width': '18.377954583', 'shell_depth': '8.977655358', 'ground_storey_height': '4.069504596', 'upper_storey_height': '3.524410831', 'storeys': '3', 'door_width': '2.496044312', 'door_height': '3.107374437', 'door_local_x': '0.000000000', 'threshold_x': '3238.890570297', 'threshold_z': '1403.664874878', 'outward_x': '0.102618934', 'outward_z': '-0.994720742'}
PROFILE=['Atelier de jeux à toupies en terre cuite', 'Atelier de jeux à toupies en terre cuite', 'occupants partagent jetons et formes', 'atelier_de_jeux_à_toupies_en_terre_cuite', 'jetons', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:top:comb']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
