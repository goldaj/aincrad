"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02432'
SCENE='E02432'
ROW={'origin': 'E02432', 'entrance_id': '102432', 'model': 'Cite7', 'sx': '0.857777774', 'sy': '1.017843008', 'sz': '1.238793102', 'shell_width': '14.273422152', 'shell_depth': '12.685241365', 'ground_storey_height': '3.655074242', 'upper_storey_height': '3.165491755', 'storeys': '3', 'door_width': '1.938577768', 'door_height': '2.790925528', 'door_local_x': '0.000000000', 'threshold_x': '3100.010840454', 'threshold_z': '1838.685902100', 'outward_x': '-0.610006878', 'outward_z': '0.792396119'}
PROFILE=['Maison des mains de soin des textiles de voyage', 'Maison des mains de soin des textiles de voyage', 'occupants partagent formes et lettres', 'maison_des_mains_de_soin_des_textiles_de_voyage', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:duster:shuttle']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
