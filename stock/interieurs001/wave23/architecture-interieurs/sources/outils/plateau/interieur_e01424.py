"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01424'
SCENE='E01424'
ROW={'origin': 'E01424', 'entrance_id': '101424', 'model': 'Cite11', 'sx': '1.256111170', 'sy': '0.965299785', 'sz': '1.010344814', 'shell_width': '20.901689865', 'shell_depth': '10.345930893', 'ground_storey_height': '3.466391528', 'upper_storey_height': '3.002082332', 'storeys': '3', 'door_width': '2.838811244', 'door_height': '2.646852011', 'door_local_x': '0.000000000', 'threshold_x': '3708.269488525', 'threshold_z': '1642.168294373', 'outward_x': '-0.446666336', 'outward_z': '0.894700611'}
PROFILE=['Maison des cahiers et petites lettres', 'Maison des cahiers et petites lettres', 'couple lecteur garde volumes et correspondance', 'cahiers_petites_lettres', 'volumes', 'effets', 'lettres', '6a5546', 'ac9674', '6f728a', 'e3dac6', '554437', 'shelf:ledgeropen:writingcase']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
