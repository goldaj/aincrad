"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01783'
SCENE='E01783'
ROW={'origin': 'E01783', 'entrance_id': '101783', 'model': 'Cite5', 'sx': '1.287222223', 'sy': '1.047894120', 'sz': '0.876724117', 'shell_width': '21.419377796', 'shell_depth': '8.977654956', 'ground_storey_height': '3.915980327', 'upper_storey_height': '3.258950714', 'storeys': '3', 'door_width': '2.909122225', 'door_height': '2.873325678', 'door_local_x': '0.000000000', 'threshold_x': '1564.071899414', 'threshold_z': '1703.502901917', 'outward_x': '-0.529771263', 'outward_z': '-0.848140559'}
PROFILE=['Maison des pots de fleurs près des métiers', 'Maison des pots de fleurs près des métiers', 'occupants partagent herbier et formes', 'maison_des_pots_de_fleurs_près_des_métiers', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:planter:shuttle']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
