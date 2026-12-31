"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e02093'
SCENE='E02093'
ROW={'origin': 'E02093', 'entrance_id': '102093', 'model': 'Rue0', 'sx': '0.887222207', 'sy': '1.186767459', 'sz': '0.834482728', 'shell_width': '14.763377519', 'shell_depth': '8.545103139', 'ground_storey_height': '4.723334486', 'upper_storey_height': '3.690846797', 'storeys': '2', 'door_width': '1.648458860', 'door_height': '3.167482348', 'door_local_x': '0.000000000', 'threshold_x': '3431.307411957', 'threshold_z': '1776.326244812', 'outward_x': '0.221718690', 'outward_z': '0.975110672'}
PROFILE=['Salon des cadrans célestes', 'Cadrans célestes', 'fabricant de cadrans et instruments d’observation', 'orbe', 'orbe', 'pupitres', 'plans', '544b41', 'a68b66', '384e6e', 'dfdac7', '847154', 'atelier']
INDEX=26
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
