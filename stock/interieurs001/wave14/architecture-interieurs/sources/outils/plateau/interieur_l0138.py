"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0138'
SCENE='L0138'
ROW={'origin': 'L0138', 'entrance_id': '300138', 'model': 'Logette2', 'sx': '1.297310850', 'sy': '1.050999999', 'sz': '1.321879432', 'shell_width': '12.101315608', 'shell_depth': '8.333127936', 'ground_storey_height': '4.255498996', 'upper_storey_height': '3.479860997', 'storeys': '3', 'door_width': '2.394835829', 'door_height': '3.023726997', 'door_local_x': '3.901013726', 'threshold_x': '2313.501396071', 'threshold_z': '2692.764188291', 'outward_x': '0.382683682', 'outward_z': '-0.923879429'}
PROFILE=['Logette de l’ornement de table', 'Logette de l’ornement de table', 'famille prépare vaisselle et décors', 'table_ornament', 'tasses', 'effets', 'souvenirs', '446361', '63a5b0', '7e5b56', 'b6e0e3', '737251', 'vie']
INDEX=11
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
