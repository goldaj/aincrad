"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0159'
SCENE='L0159'
ROW={'origin': 'L0159', 'entrance_id': '300159', 'model': 'Logette2', 'sx': '1.285886581', 'sy': '1.049100041', 'sz': '1.322601309', 'shell_width': '11.994750032', 'shell_depth': '8.337678650', 'ground_storey_height': '4.247806068', 'upper_storey_height': '3.473570237', 'storeys': '3', 'door_width': '2.373746629', 'door_height': '3.018260819', 'door_local_x': '3.866660950', 'threshold_x': '2938.729215412', 'threshold_z': '4538.575754661', 'outward_x': '0.652363213', 'outward_z': '-0.757906484'}
PROFILE=['Foyer des petits échantillons de tissus', 'Foyer des petits échantillons de tissus', 'couple compare motifs de tissu', 'fabric_couple', 'textile', 'effets', 'graphique', '583755', 'a35f90', '4f7954', 'e8bcd5', '566d75', 'vie']
INDEX=16
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
