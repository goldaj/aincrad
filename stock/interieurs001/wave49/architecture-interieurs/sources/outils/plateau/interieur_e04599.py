"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04599'
SCENE='E04599'
ROW={'origin': 'E04599', 'entrance_id': '104599', 'model': 'Cite7', 'sx': '0.816111110', 'sy': '1.049378872', 'sz': '1.162068958', 'shell_width': '13.580088866', 'shell_depth': '11.899586127', 'ground_storey_height': '3.768319529', 'upper_storey_height': '3.263568292', 'storeys': '3', 'door_width': '1.844411108', 'door_height': '2.877396867', 'door_local_x': '0.000000000', 'threshold_x': '806.699451904', 'threshold_z': '2255.631109314', 'outward_x': '-0.588349907', 'outward_z': '0.808606448'}
PROFILE=['Atelier des plaques de rangement', 'Atelier des plaques de rangement', 'occupants partagent formes et graphique', 'atelier_des_plaques_de_rangement', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:moulding:memorybox']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
