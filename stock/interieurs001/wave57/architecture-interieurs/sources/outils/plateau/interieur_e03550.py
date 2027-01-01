"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03550'
SCENE='E03550'
ROW={'origin': 'E03550', 'entrance_id': '103550', 'model': 'Cite4', 'sx': '0.793888897', 'sy': '1.039785028', 'sz': '1.071551730', 'shell_width': '13.210311250', 'shell_depth': '10.972689718', 'ground_storey_height': '3.981336870', 'upper_storey_height': '3.233731436', 'storeys': '2', 'door_width': '1.794188908', 'door_height': '2.851090545', 'door_local_x': '0.000000000', 'threshold_x': '2046.093477478', 'threshold_z': '2059.331433716', 'outward_x': '0.434445254', 'outward_z': '0.900698241'}
PROFILE=['Maison des gardes de tissus de fenêtre', 'Maison des gardes de tissus de fenêtre', 'occupants partagent formes et lettres', 'maison_des_gardes_de_tissus_de_fenêtre', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:loom:candlestand']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
