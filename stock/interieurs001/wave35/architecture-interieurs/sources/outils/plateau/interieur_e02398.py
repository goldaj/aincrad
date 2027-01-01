"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02398'
SCENE='E02398'
ROW={'origin': 'E02398', 'entrance_id': '102398', 'model': 'Cite10', 'sx': '0.755555550', 'sy': '0.998438179', 'sz': '1.008620663', 'shell_width': '12.572444358', 'shell_depth': '10.328275591', 'ground_storey_height': '4.024704302', 'upper_storey_height': '3.105142738', 'storeys': '2', 'door_width': '1.707555544', 'door_height': '2.737717488', 'door_local_x': '0.000000000', 'threshold_x': '1159.765520287', 'threshold_z': '1833.219749756', 'outward_x': '-0.074456594', 'outward_z': '0.997224255'}
PROFILE=['Cercle des dessins de carreaux', 'Cercle des dessins de carreaux', 'occupants partagent graphique et formes', 'cercle_des_dessins_de_carreaux', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'chestdesk:tilemodel:slate']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
