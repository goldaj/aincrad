"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e02204'
SCENE='E02204'
ROW={'origin': 'E02204', 'entrance_id': '102204', 'model': 'Cite9', 'sx': '1.071666647', 'sy': '0.975855410', 'sz': '0.920689668', 'shell_width': '17.832533000', 'shell_depth': '9.427862205', 'ground_storey_height': '3.646771668', 'upper_storey_height': '3.034910325', 'storeys': '3', 'door_width': '2.421966621', 'door_height': '2.675795534', 'door_local_x': '0.000000000', 'threshold_x': '2937.383027534', 'threshold_z': '1787.041477966', 'outward_x': '-0.122389019', 'outward_z': '-0.992482205'}
PROFILE=['Atelier des petits éléments de mesure', 'Atelier des petits éléments de mesure', 'apprentis découvrent poids et règles', 'elements_mesure', 'formes', 'effets', 'jetons', '735741', 'b18b5f', '6f728a', 'ded9ca', '59422f', 'counter:scale:measure']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
