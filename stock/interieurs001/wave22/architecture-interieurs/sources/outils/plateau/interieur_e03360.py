"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e03360'
SCENE='E03360'
ROW={'origin': 'E03360', 'entrance_id': '103360', 'model': 'Cite5', 'sx': '0.888333358', 'sy': '0.971659720', 'sz': '0.959482771', 'shell_width': '14.781867073', 'shell_depth': '9.825103571', 'ground_storey_height': '3.631092373', 'upper_storey_height': '3.021861729', 'storeys': '3', 'door_width': '2.007633389', 'door_height': '2.664290952', 'door_local_x': '0.000000000', 'threshold_x': '1013.938306851', 'threshold_z': '2017.272191162', 'outward_x': '0.011867960', 'outward_z': '0.999929573'}
PROFILE=['Cercle des notes de jardin', 'Cercle des notes de jardin', 'couple classe plantes et carnets personnels', 'notes_jardin', 'herbier', 'effets', 'volumes', '574b41', '988776', '65766c', 'e5dcc9', '463b33', 'shelf:herbariumopen:ledgeropen']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
