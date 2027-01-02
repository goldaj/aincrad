"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03686'
SCENE='E03686'
ROW={'origin': 'E03686', 'entrance_id': '103686', 'model': 'Cite3', 'sx': '1.381111093', 'sy': '1.141302824', 'sz': '0.917241380', 'shell_width': '22.981688581', 'shell_depth': '9.392551735', 'ground_storey_height': '4.098418441', 'upper_storey_height': '3.549451783', 'storeys': '3', 'door_width': '3.121311069', 'door_height': '3.129452343', 'door_local_x': '0.000000000', 'threshold_x': '1980.329021149', 'threshold_z': '2092.256168213', 'outward_x': '0.532137631', 'outward_z': '0.846657866'}
PROFILE=['Remise des rayons pour cartes de passages', 'Remise des rayons pour cartes de passages', 'occupants partagent effets et carte', 'remise_des_rayons_pour_cartes_de_passages', 'effets', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'shelf:rack:routeboard']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
