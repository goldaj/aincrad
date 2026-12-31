"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0054'
SCENE='L0054'
ROW={'origin': 'L0054', 'entrance_id': '300054', 'model': 'Logette1', 'sx': '1.376638459', 'sy': '1.093299985', 'sz': '1.296422013', 'shell_width': '12.841283549', 'shell_depth': '8.172644369', 'ground_storey_height': '4.426771639', 'upper_storey_height': '3.619916250', 'storeys': '2', 'door_width': '2.541274596', 'door_height': '3.145424057', 'door_local_x': '-4.139551847', 'threshold_x': '2585.814700950', 'threshold_z': '3276.299031662', 'outward_x': '-0.474549043', 'outward_z': '-0.880229064'}
PROFILE=['Foyer du marchand au repos', 'Foyer du marchand au repos', 'habitant range les affaires après le marché', 'market_rest', 'sacs', 'effets', 'pots', '324f36', '68b281', '794f71', 'bce8d1', '756056', 'vie']
INDEX=6
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
