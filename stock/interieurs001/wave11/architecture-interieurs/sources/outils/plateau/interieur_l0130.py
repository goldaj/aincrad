"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0130'
SCENE='L0130'
ROW={'origin': 'L0130', 'entrance_id': '300130', 'model': 'Logette5', 'sx': '1.336181139', 'sy': '1.095100045', 'sz': '1.285752913', 'shell_width': '12.463897662', 'shell_depth': '8.105386362', 'ground_storey_height': '4.434060083', 'upper_storey_height': '3.625876250', 'storeys': '2', 'door_width': '2.466590382', 'door_height': '3.150602830', 'door_local_x': '4.017896684', 'threshold_x': '3513.460169430', 'threshold_z': '4015.226508651', 'outward_x': '0.223249957', 'outward_z': '0.974761231'}
PROFILE=['Logette des torchons de cuisine', 'Logette des torchons de cuisine', 'famille qui prépare torchons et linge', 'kitchen_cloth', 'textile', 'réserve', 'pain', '385436', '60ab72', '6b4f77', 'ace3b7', '755456', 'vie']
INDEX=6
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
