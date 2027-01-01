"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02142'
SCENE='E02142'
ROW={'origin': 'E02142', 'entrance_id': '102142', 'model': 'Cite4', 'sx': '0.819444444', 'sy': '1.031490445', 'sz': '1.062931027', 'shell_width': '13.635555542', 'shell_depth': '10.884413720', 'ground_storey_height': '3.949576914', 'upper_storey_height': '3.207935284', 'storeys': '2', 'door_width': '1.851944443', 'door_height': '2.828346801', 'door_local_x': '0.000000000', 'threshold_x': '4461.479088898', 'threshold_z': '1785.975972900', 'outward_x': '-0.325403125', 'outward_z': '0.945575384'}
PROFILE=['Foyer des intendants de jardins', 'Foyer des intendants de jardins', 'occupants partagent herbier et lettres', 'foyer_des_intendants_de_jardins', 'herbier', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:planter:scale']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
