"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00679'
SCENE='E00679'
ROW={'origin': 'E00679', 'entrance_id': '100679', 'model': 'Cite4', 'sx': '1.398333360', 'sy': '1.019901037', 'sz': '1.247413750', 'shell_width': '23.268267110', 'shell_depth': '12.773516796', 'ground_storey_height': '3.905201072', 'upper_storey_height': '3.171892226', 'storeys': '2', 'door_width': '3.160233393', 'door_height': '2.796568644', 'door_local_x': '0.000000000', 'threshold_x': '3715.390787964', 'threshold_z': '1441.011796875', 'outward_x': '0.109734305', 'outward_z': '-0.993960956'}
PROFILE=['Cercle des pesées de couleurs', 'Cercle des pesées de couleurs', 'occupants partagent graphique et formes', 'cercle_des_pesées_de_couleurs', 'graphique', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:scale:pigmenttray']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
