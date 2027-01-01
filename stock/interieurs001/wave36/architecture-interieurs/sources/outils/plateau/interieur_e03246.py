"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03246'
SCENE='E03246'
ROW={'origin': 'E03246', 'entrance_id': '103246', 'model': 'Cite7', 'sx': '1.342777830', 'sy': '1.040404677', 'sz': '1.072413838', 'shell_width': '22.343823097', 'shell_depth': '10.981517697', 'ground_storey_height': '3.736093197', 'upper_storey_height': '3.235658547', 'storeys': '3', 'door_width': '3.034677897', 'door_height': '2.852789625', 'door_local_x': '0.000000000', 'threshold_x': '2052.908964691', 'threshold_z': '1994.796804199', 'outward_x': '-0.249704039', 'outward_z': '0.968322205'}
PROFILE=['Atelier des motifs de textile', 'Atelier des motifs de textile', 'occupants partagent textile et graphique', 'atelier_des_motifs_de_textile', 'textile', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:weavepanel:comb']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
