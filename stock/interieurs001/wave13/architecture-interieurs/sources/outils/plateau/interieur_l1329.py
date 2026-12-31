"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l1329'
SCENE='L1329'
ROW={'origin': 'L1329', 'entrance_id': '301329', 'model': 'Logette5', 'sx': '1.467417359', 'sy': '0.952700019', 'sz': '1.448066711', 'shell_width': '13.688069128', 'shell_depth': '9.128612549', 'ground_storey_height': '3.857482376', 'upper_storey_height': '3.154389763', 'storeys': '2', 'door_width': '2.708852445', 'door_height': '2.740917954', 'door_local_x': '4.412524000', 'threshold_x': '2548.984228236', 'threshold_z': '3715.737378434', 'outward_x': '1.000000000', 'outward_z': '0.000000020'}
PROFILE=['Logette du rangement textile familial', 'Logette du rangement textile familial', 'famille range travaux de couture', 'family_linen', 'textile', 'effets', 'boites', '3d615e', '63a4ab', '9c6568', 'bcdde8', '737556', 'vie']
INDEX=29
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
