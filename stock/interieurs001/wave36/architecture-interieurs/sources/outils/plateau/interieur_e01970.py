"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01970'
SCENE='E01970'
ROW={'origin': 'E01970', 'entrance_id': '101970', 'model': 'Cite3', 'sx': '0.977222201', 'sy': '1.063485622', 'sz': '1.231896542', 'shell_width': '16.260977419', 'shell_depth': '12.614620592', 'ground_storey_height': '3.818976870', 'upper_storey_height': '3.307440286', 'storeys': '3', 'door_width': '2.208522173', 'door_height': '2.916077577', 'door_local_x': '0.000000000', 'threshold_x': '3695.590521240', 'threshold_z': '1755.007067871', 'outward_x': '-0.445416666', 'outward_z': '0.895323402'}
PROFILE=['Cercle des ouvrages de couture', 'Cercle des ouvrages de couture', 'occupants partagent textile et formes', 'cercle_des_ouvrages_de_couture', 'textile', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:sewingbox:comb']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
