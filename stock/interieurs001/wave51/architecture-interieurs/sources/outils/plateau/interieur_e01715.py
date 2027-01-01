"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01715'
SCENE='E01715'
ROW={'origin': 'E01715', 'entrance_id': '101715', 'model': 'Cite0', 'sx': '1.139444468', 'sy': '1.085684538', 'sz': '1.061206903', 'shell_width': '18.960355950', 'shell_depth': '10.866758690', 'ground_storey_height': '4.157086096', 'upper_storey_height': '3.376478913', 'storeys': '2', 'door_width': '2.575144498', 'door_height': '2.976947003', 'door_local_x': '0.000000000', 'threshold_x': '4429.374692535', 'threshold_z': '1700.151263428', 'outward_x': '-0.407693068', 'outward_z': '0.913119030'}
PROFILE=['Atelier des bandes de tissage', 'Atelier des bandes de tissage', 'occupants partagent formes et graphique', 'atelier_des_bandes_de_tissage', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:loom:tilemodel']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
