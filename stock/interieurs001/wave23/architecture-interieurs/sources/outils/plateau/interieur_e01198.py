"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01198'
SCENE='E01198'
ROW={'origin': 'E01198', 'entrance_id': '101198', 'model': 'Cite11', 'sx': '0.777777770', 'sy': '1.159767628', 'sz': '1.087068956', 'shell_width': '12.942222100', 'shell_depth': '11.131586113', 'ground_storey_height': '4.164725551', 'upper_storey_height': '3.606877322', 'storeys': '3', 'door_width': '1.757777761', 'door_height': '3.180082835', 'door_local_x': '0.000000000', 'threshold_x': '4190.958280334', 'threshold_z': '1589.747571716', 'outward_x': '-0.506936704', 'outward_z': '0.861983282'}
PROFILE=['Atelier des modèles de portes civils', 'Atelier des modèles de portes civils', 'menuisiers préparent assemblages miniatures non canoniques', 'modeles_portes_civiles', 'maquette', 'effets', 'plans', '594739', '9b826b', '8b6656', 'ded9ca', '44372c', 'chestdesk:modelarch:measure']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
