"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00847'
SCENE='E00847'
ROW={'origin': 'E00847', 'entrance_id': '100847', 'model': 'Cite10', 'sx': '0.893888893', 'sy': '1.021340251', 'sz': '1.114655174', 'shell_width': '14.874311179', 'shell_depth': '11.414068980', 'ground_storey_height': '4.117022552', 'upper_storey_height': '3.176368181', 'storeys': '2', 'door_width': '2.020188898', 'door_height': '2.800514968', 'door_local_x': '0.000000000', 'threshold_x': '1691.304775391', 'threshold_z': '1490.583978271', 'outward_x': '-0.615936474', 'outward_z': '-0.787795824'}
PROFILE=['Cercle des pesées en atelier', 'Cercle des pesées en atelier', 'occupants partagent formes et volumes', 'cercle_des_pesées_en_atelier', 'formes', 'effets', 'volumes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:scale:ledgeropen']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
