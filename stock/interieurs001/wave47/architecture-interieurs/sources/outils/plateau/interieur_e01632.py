"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01632'
SCENE='E01632'
ROW={'origin': 'E01632', 'entrance_id': '101632', 'model': 'Cite4', 'sx': '0.916666649', 'sy': '1.067799807', 'sz': '1.064655155', 'shell_width': '15.253333045', 'shell_depth': '10.902068791', 'ground_storey_height': '4.088605459', 'upper_storey_height': '3.320857399', 'storeys': '2', 'door_width': '2.071666628', 'door_height': '2.927907070', 'door_local_x': '0.000000000', 'threshold_x': '1407.480134888', 'threshold_z': '1684.622210999', 'outward_x': '-0.645724244', 'outward_z': '0.763570692'}
PROFILE=['Atelier des toiles à motifs fins', 'Atelier des toiles à motifs fins', 'occupants partagent graphique et formes', 'atelier_des_toiles_à_motifs_fins', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:weavepanel:comb']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
