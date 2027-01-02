"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02344'
SCENE='E02344'
ROW={'origin': 'E02344', 'entrance_id': '102344', 'model': 'Cite3', 'sx': '1.023333361', 'sy': '1.081161499', 'sz': '1.021551722', 'shell_width': '17.028267130', 'shell_depth': '10.460689638', 'ground_storey_height': '3.882450943', 'upper_storey_height': '3.362412262', 'storeys': '3', 'door_width': '2.312733396', 'door_height': '2.964544830', 'door_local_x': '0.000000000', 'threshold_x': '3542.273566666', 'threshold_z': '1823.635061646', 'outward_x': '0.157468686', 'outward_z': '0.987523981'}
PROFILE=['École des croquis de trames sous chandelle', 'École des croquis de trames sous chandelle', 'occupants partagent graphique et formes', 'école_des_croquis_de_trames_sous_chandelle', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'shelf:slate:candlestand']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
