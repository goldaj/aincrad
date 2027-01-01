"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01754'
SCENE='E01754'
ROW={'origin': 'E01754', 'entrance_id': '101754', 'model': 'Cite0', 'sx': '0.916111079', 'sy': '1.006850958', 'sz': '0.843103438', 'shell_width': '15.244088352', 'shell_depth': '8.633379205', 'ground_storey_height': '3.855232318', 'upper_storey_height': '3.131306479', 'storeys': '2', 'door_width': '2.070411038', 'door_height': '2.760785326', 'door_local_x': '0.000000000', 'threshold_x': '4037.381658936', 'threshold_z': '1698.714074097', 'outward_x': '0.570283526', 'outward_z': '-0.821447929'}
PROFILE=['Foyer des gardiens du dépôt de linge', 'Foyer des gardiens du dépôt de linge', 'occupants partagent effets et lettres', 'foyer_des_gardiens_du_dépôt_de_linge', 'effets', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:duster:weavepanel']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
