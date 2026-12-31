"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e04443'
SCENE='E04443'
ROW={'origin': 'E04443', 'entrance_id': '104443', 'model': 'Cite0', 'sx': '0.859444425', 'sy': '0.985568166', 'sz': '0.850862067', 'shell_width': '14.301155226', 'shell_depth': '8.712827569', 'ground_storey_height': '3.773740507', 'upper_storey_height': '3.065116996', 'storeys': '2', 'door_width': '1.942344400', 'door_height': '2.702427911', 'door_local_x': '0.000000000', 'threshold_x': '4293.619942627', 'threshold_z': '2221.211503296', 'outward_x': '0.325898182', 'outward_z': '-0.945404874'}
PROFILE=['Maison des apprentis du relief', 'Apprentis du relief', 'étudiants des volumes et de la gravure fictive', 'relief_steles', 'pierres', 'bancs', 'formes', '726344', 'a99067', '596e62', 'e5ddd0', '8c6558', 'atelier']
INDEX=24
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
