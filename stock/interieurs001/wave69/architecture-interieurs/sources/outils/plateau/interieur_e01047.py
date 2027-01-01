"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01047'
SCENE='E01047'
ROW={'origin': 'E01047', 'entrance_id': '101047', 'model': 'Cite7', 'sx': '0.949444468', 'sy': '1.006531000', 'sz': '1.163793064', 'shell_width': '15.798755946', 'shell_depth': '11.917240974', 'ground_storey_height': '3.614452821', 'upper_storey_height': '3.130311410', 'storeys': '3', 'door_width': '2.145744497', 'door_height': '2.759908002', 'door_local_x': '0.000000000', 'threshold_x': '3630.708047638', 'threshold_z': '1539.221000977', 'outward_x': '0.190980308', 'outward_z': '-0.981593868'}
PROFILE=['Cabinet des outils de soin de coiffure', 'Cabinet des outils de soin de coiffure', 'occupants partagent effets et lettres', 'cabinet_des_outils_de_soin_de_coiffure', 'effets', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:comb:writingcase']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
