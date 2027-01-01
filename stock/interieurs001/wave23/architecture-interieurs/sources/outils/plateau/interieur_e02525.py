"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02525'
SCENE='E02525'
ROW={'origin': 'E02525', 'entrance_id': '102525', 'model': 'Cite11', 'sx': '0.777222227', 'sy': '1.120728612', 'sz': '1.196551722', 'shell_width': '12.932977865', 'shell_depth': '12.252689632', 'ground_storey_height': '4.024536445', 'upper_storey_height': '3.485465983', 'storeys': '3', 'door_width': '1.756522234', 'door_height': '3.073037854', 'door_local_x': '0.000000000', 'threshold_x': '1053.814110413', 'threshold_z': '1856.799698486', 'outward_x': '0.472396937', 'outward_z': '0.881385917'}
PROFILE=['Salle des jeunes bâtisseurs civils', 'Salle des jeunes bâtisseurs civils', 'apprentis assemblent petits modèles', 'jeunes_batisseurs', 'maquette', 'effets', 'plans', '574b41', '988776', '65766c', 'e8e0d2', '463b33', 'pairedplinth:modelarch:bridge']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
