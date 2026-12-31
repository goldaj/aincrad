"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10 import construire as build,lancer
CLE='l0285'
SCENE='L0285'
ROW={'origin': 'L0285', 'entrance_id': '300285', 'model': 'Logette2', 'sx': '1.308477186', 'sy': '1.088000059', 'sz': '1.245187285', 'shell_width': '12.205475190', 'shell_depth': '7.849660645', 'ground_storey_height': '4.405312239', 'upper_storey_height': '3.602368196', 'storeys': '3', 'door_width': '2.415448885', 'door_height': '3.130176170', 'door_local_x': '3.934590898', 'threshold_x': '2207.785464290', 'threshold_z': '3843.340638624', 'outward_x': '0.788869498', 'outward_z': '0.614560749'}
PROFILE=['Logette des deux livres préférés', 'Logette des deux livres préférés', 'couple prépare lectures du soir', 'favorite_books', 'volumes', 'effets', 'bougies', '6a5546', 'ac9674', '6d795e', 'ded9ca', '554437', 'chestdesk:bookrest:candlestand']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
