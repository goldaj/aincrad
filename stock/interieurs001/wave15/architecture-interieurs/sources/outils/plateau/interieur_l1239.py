"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9_1 import construire as build,lancer
CLE='l1239'
SCENE='L1239'
ROW={'origin': 'L1239', 'entrance_id': '301239', 'model': 'Logette5', 'sx': '1.567076445', 'sy': '0.972500026', 'sz': '1.512248993', 'shell_width': '14.617689075', 'shell_depth': '9.533217651', 'ground_storey_height': '3.937652606', 'upper_storey_height': '3.219947587', 'storeys': '2', 'door_width': '2.892823117', 'door_height': '2.797882575', 'door_local_x': '4.712198869', 'threshold_x': '2539.653314589', 'threshold_z': '3793.352093005', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Logette des outils de soin du linge', 'Logette des outils de soin du linge', 'habitant entretient linge et étoffes', 'linen_tools', 'textile', 'effets', 'cordes', '6a5546', 'ac9674', '8a815f', 'e3dac6', '554437', 'counter:duster:comb']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
