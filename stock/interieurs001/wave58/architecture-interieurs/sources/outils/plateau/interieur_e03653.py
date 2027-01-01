"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03653'
SCENE='E03653'
ROW={'origin': 'E03653', 'entrance_id': '103653', 'model': 'Cite9', 'sx': '0.977222237', 'sy': '1.030862331', 'sz': '1.171551771', 'shell_width': '16.260978017', 'shell_depth': '11.996690140', 'ground_storey_height': '3.852332532', 'upper_storey_height': '3.205981851', 'storeys': '3', 'door_width': '2.208522255', 'door_height': '2.826624513', 'door_local_x': '0.000000000', 'threshold_x': '3240.961428528', 'threshold_z': '2075.255000610', 'outward_x': '0.245307376', 'outward_z': '-0.969445352'}
PROFILE=['Maison des gardes de tissus de jeux', 'Maison des gardes de tissus de jeux', 'occupants partagent formes et jetons', 'maison_des_gardes_de_tissus_de_jeux', 'formes', 'effets', 'jetons', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:loom:gameboard']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
