"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l0420'
SCENE='L0420'
ROW={'origin': 'L0420', 'entrance_id': '300420', 'model': 'Logette0', 'sx': '1.158364808', 'sy': '0.992500007', 'sz': '1.151382309', 'shell_width': '10.805226932', 'shell_depth': '7.258314079', 'ground_storey_height': '4.018632529', 'upper_storey_height': '3.286167524', 'storeys': '3', 'door_width': '2.138341436', 'door_height': '2.855422521', 'door_local_x': '0.000000000', 'threshold_x': '3441.762454937', 'threshold_z': '4211.686938311', 'outward_x': '0.225631300', 'outward_z': '0.974212768'}
PROFILE=['Foyer des échantillons de tissus', 'Foyer des échantillons de tissus', 'famille expose broderies et couleurs', 'echantillons_tissus', 'textile', 'effets', 'formes', '574b41', '988776', '6c8390', 'e9dfcf', '463b33', 'framed:embroidery:pigmenttray']
INDEX=10
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
