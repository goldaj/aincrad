"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04534'
SCENE='E04534'
ROW={'origin': 'E04534', 'entrance_id': '104534', 'model': 'Cite6', 'sx': '1.256666625', 'sy': '0.994785190', 'sz': '1.097413821', 'shell_width': '20.910932638', 'shell_depth': '11.237517524', 'ground_storey_height': '4.009979099', 'upper_storey_height': '3.093781940', 'storeys': '2', 'door_width': '2.840066572', 'door_height': '2.727700990', 'door_local_x': '0.000000000', 'threshold_x': '1379.187912445', 'threshold_z': '2245.383299561', 'outward_x': '-0.402586923', 'outward_z': '0.915381762'}
PROFILE=['Cercle des cadres de reprise', 'Cercle des cadres de reprise', 'occupants partagent textile et formes', 'cercle_des_cadres_de_reprise', 'textile', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'counter:loom:duster']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
