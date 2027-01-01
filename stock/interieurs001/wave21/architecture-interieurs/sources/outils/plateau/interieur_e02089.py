"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02089'
SCENE='E02089'
ROW={'origin': 'E02089', 'entrance_id': '102089', 'model': 'Cite3', 'sx': '0.892222242', 'sy': '1.058097482', 'sz': '1.010344808', 'shell_width': '14.846578112', 'shell_depth': '10.345930834', 'ground_storey_height': '3.799628057', 'upper_storey_height': '3.290683168', 'storeys': '3', 'door_width': '2.016422268', 'door_height': '2.901303295', 'door_local_x': '0.000000000', 'threshold_x': '3938.141867065', 'threshold_z': '1766.374434204', 'outward_x': '0.423725216', 'outward_z': '-0.905790782'}
PROFILE=['Salle des modèles de charpente', 'Salle des modèles de charpente', 'apprentis bâtisseurs étudient petits assemblages', 'modeles_charpente', 'maquette', 'effets', 'plans', '6a5546', 'ac9674', '6c8390', 'e3dac6', '554437', 'steppedbench:modelarch:moulding']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
