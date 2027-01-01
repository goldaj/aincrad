"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01984'
SCENE='E01984'
ROW={'origin': 'E01984', 'entrance_id': '101984', 'model': 'Cite7', 'sx': '1.227222280', 'sy': '0.975297928', 'sz': '0.968103436', 'shell_width': '20.420978738', 'shell_depth': '9.913379182', 'ground_storey_height': '3.502294859', 'upper_storey_height': '3.033176556', 'storeys': '3', 'door_width': '2.773522353', 'door_height': '2.674266918', 'door_local_x': '0.000000000', 'threshold_x': '2942.561013107', 'threshold_z': '1747.239512329', 'outward_x': '-0.050244317', 'outward_z': '-0.998736957'}
PROFILE=['Maison des copistes de parterres', 'Maison des copistes de parterres', 'occupants partagent lettres et herbier', 'maison_des_copistes_de_parterres', 'lettres', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:writingcase:planter']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
