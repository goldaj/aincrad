"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00105'
SCENE='E00105'
ROW={'origin': 'E00105', 'entrance_id': '100105', 'model': 'Cite9', 'sx': '1.316111163', 'sy': '1.017778635', 'sz': '0.999137940', 'shell_width': '21.900089749', 'shell_depth': '10.231172502', 'ground_storey_height': '3.803438759', 'upper_storey_height': '3.165291555', 'storeys': '3', 'door_width': '2.974411228', 'door_height': '2.790749017', 'door_local_x': '0.000000000', 'threshold_x': '3381.679389801', 'threshold_z': '1256.242095337', 'outward_x': '-0.316808069', 'outward_z': '0.948489666'}
PROFILE=['Salle des outils de petite menuiserie', 'Salle des outils de petite menuiserie', 'occupants partagent formes et plans', 'salle_des_outils_de_petite_menuiserie', 'formes', 'effets', 'plans', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:duster:moulding']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
