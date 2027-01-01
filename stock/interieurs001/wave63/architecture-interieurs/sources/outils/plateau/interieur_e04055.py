"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04055'
SCENE='E04055'
ROW={'origin': 'E04055', 'entrance_id': '104055', 'model': 'Cite4', 'sx': '1.231666657', 'sy': '1.084184051', 'sz': '1.025862079', 'shell_width': '20.494933179', 'shell_depth': '10.504827687', 'ground_storey_height': '4.151340730', 'upper_storey_height': '3.371812397', 'storeys': '2', 'door_width': '2.783566646', 'door_height': '2.972832667', 'door_local_x': '0.000000000', 'threshold_x': '786.651945190', 'threshold_z': '2163.487008972', 'outward_x': '-0.601257334', 'outward_z': '0.799055454'}
PROFILE=['Maison des gardes de tissus de fête de marché', 'Maison des gardes de tissus de fête de marché', 'occupants partagent formes et lettres', 'maison_des_gardes_de_tissus_de_fête_de_marché', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'steppedbench:loom:breadboard']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
