"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01635'
SCENE='E01635'
ROW={'origin': 'E01635', 'entrance_id': '101635', 'model': 'Cite5', 'sx': '1.266666700', 'sy': '1.107478380', 'sz': '0.993965490', 'shell_width': '21.077333890', 'shell_depth': '10.178206621', 'ground_storey_height': '4.138646707', 'upper_storey_height': '3.444257762', 'storeys': '3', 'door_width': '2.862666742', 'door_height': '3.036705719', 'door_local_x': '0.000000000', 'threshold_x': '1575.986859131', 'threshold_z': '1685.466264954', 'outward_x': '0.441505850', 'outward_z': '0.897258371'}
PROFILE=['Maison des petits cadres de tissage', 'Maison des petits cadres de tissage', 'occupants partagent textile et formes', 'petits_cadres_de_tissage', 'textile', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:braidframe:weavepanel']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
