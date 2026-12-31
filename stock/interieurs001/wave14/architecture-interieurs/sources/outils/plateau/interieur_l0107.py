"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0107'
SCENE='L0107'
ROW={'origin': 'L0107', 'entrance_id': '300107', 'model': 'Logette1', 'sx': '1.397687615', 'sy': '1.052600026', 'sz': '1.241602011', 'shell_width': '13.037630073', 'shell_depth': '7.827059078', 'ground_storey_height': '4.261977506', 'upper_storey_height': '3.485158687', 'storeys': '2', 'door_width': '2.580131337', 'door_height': '3.028330275', 'door_local_x': '-4.202846658', 'threshold_x': '2412.337719850', 'threshold_z': '4119.935650648', 'outward_x': '0.469317153', 'outward_z': '-0.883029677'}
PROFILE=['Foyer des petites plantes partagées', 'Foyer des petites plantes partagées', 'voisinage garde diverses jardinières', 'shared_garden', 'pots', 'effets', 'herbier', '44634c', '569975', '95657f', 'b6e3c8', '735b51', 'vie']
INDEX=8
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
