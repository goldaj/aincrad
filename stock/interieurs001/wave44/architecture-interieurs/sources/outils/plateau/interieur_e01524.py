"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01524'
SCENE='E01524'
ROW={'origin': 'E01524', 'entrance_id': '101524', 'model': 'Cite11', 'sx': '1.342777825', 'sy': '1.053623319', 'sz': '1.077586219', 'shell_width': '22.343823014', 'shell_depth': '11.034482878', 'ground_storey_height': '3.783561337', 'upper_storey_height': '3.276768521', 'storeys': '3', 'door_width': '3.034677885', 'door_height': '2.889035140', 'door_local_x': '0.000000000', 'threshold_x': '3343.563299255', 'threshold_z': '1654.848674316', 'outward_x': '0.593278379', 'outward_z': '-0.804997369'}
PROFILE=['Maison des marchands lecteurs', 'Maison des marchands lecteurs', 'occupants partagent lettres et formes', 'maison_des_marchands_lecteurs', 'lettres', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:ledgeropen:scale']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
