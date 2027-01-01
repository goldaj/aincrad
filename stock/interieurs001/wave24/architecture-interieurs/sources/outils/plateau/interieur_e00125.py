"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00125'
SCENE='E00125'
ROW={'origin': 'E00125', 'entrance_id': '100125', 'model': 'Cite4', 'sx': '1.366111078', 'sy': '1.086573005', 'sz': '1.134482771', 'shell_width': '22.732088331', 'shell_depth': '11.617103572', 'ground_storey_height': '4.160488035', 'upper_storey_height': '3.379242045', 'storeys': '2', 'door_width': '3.087411035', 'door_height': '2.979383179', 'door_local_x': '0.000000000', 'threshold_x': '2150.154562683', 'threshold_z': '1255.225489502', 'outward_x': '0.556875646', 'outward_z': '-0.830595879'}
PROFILE=['Salle des petits cercles de lecture', 'Salle des petits cercles de lecture', 'amis lecteurs partagent carnets et livres', 'cercles_lecture', 'volumes', 'effets', 'lettres', '574b41', '988776', '9a7567', 'e3dac6', '463b33', 'desk:ledgeropen:bookrest']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
