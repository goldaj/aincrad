"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0008'
SCENE='L0008'
ROW={'origin': 'L0008', 'entrance_id': '300008', 'model': 'Logette0', 'sx': '1.383744032', 'sy': '0.999800026', 'sz': '1.331125422', 'shell_width': '12.907564331', 'shell_depth': '8.391414662', 'ground_storey_height': '4.048190307', 'upper_storey_height': '3.310337887', 'storeys': '3', 'door_width': '2.554391483', 'door_height': '2.876424676', 'door_local_x': '0.000000000', 'threshold_x': '3078.170908196', 'threshold_z': '3505.705985050', 'outward_x': '-0.531546801', 'outward_z': '0.847028924'}
PROFILE=['Foyer du premier contrat', 'Foyer du premier contrat', 'jeune aventurier recopie ses engagements de voyage', 'first_contract', 'lettres', 'effets', 'sacs', '524437', '998256', '4e5b73', 'e3d1b6', '625173', 'vie']
INDEX=0
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
