"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1204'
SCENE='L1204'
ROW={'origin': 'L1204', 'entrance_id': '301204', 'model': 'Logette5', 'sx': '1.590309620', 'sy': '0.946300030', 'sz': '1.518108249', 'shell_width': '14.834408134', 'shell_depth': '9.570154400', 'ground_storey_height': '3.831568820', 'upper_storey_height': '3.133199399', 'storeys': '2', 'door_width': '2.935711558', 'door_height': '2.722505186', 'door_local_x': '4.782061027', 'threshold_x': '2614.389238761', 'threshold_z': '4014.115155325', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Foyer des échantillons de couleurs', 'Foyer des échantillons de couleurs', 'couple prépare décoration de son logement', 'color_home', 'graphique', 'effets', 'textile', '574b41', '988776', '8a815f', 'e3dac6', '463b33', 'framed:pigmenttray:embroidery']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
