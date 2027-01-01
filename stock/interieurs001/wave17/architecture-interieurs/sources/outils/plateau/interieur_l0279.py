"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l0279'
SCENE='L0279'
ROW={'origin': 'L0279', 'entrance_id': '300279', 'model': 'Logette2', 'sx': '1.313348995', 'sy': '1.028800011', 'sz': '1.244477001', 'shell_width': '12.250919425', 'shell_depth': '7.845183012', 'ground_storey_height': '4.165611243', 'upper_storey_height': '3.406356835', 'storeys': '3', 'door_width': '2.424442245', 'door_height': '2.959857631', 'door_local_x': '3.949240428', 'threshold_x': '2174.048859351', 'threshold_z': '3364.821581605', 'outward_x': '0.593980947', 'outward_z': '-0.804479108'}
PROFILE=['Foyer des petites maquettes de décor', 'Foyer des petites maquettes de décor', 'famille prépare modèles ornementaux', 'decoration_models', 'maquette', 'effets', 'plans', '594739', '9b826b', '8b6656', 'e9dfcf', '44372c', 'pairedplinth:moulding:bridge']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
