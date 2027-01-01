"""E08409 — Maison-atelier de montage des petites housses à boucles jumelles ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E08409', 'entrance_id': '108409', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+11', 'plan_x': '2006.530000000', 'plan_z': '3115.130000000', 'game_x': '4840.529785156', 'game_y': '0.229999989', 'game_z': '2897.129882812', 'angle_rad': '0.472809702', 'sx': '0.854444429', 'sy': '0.952683985', 'sz': '0.869827617', 'threshold_x': '4838.501699982', 'threshold_z': '2901.094815063', 'outward_x': '-0.455389535', 'outward_z': '0.890292295', 'shell_width': '14.217955305', 'shell_depth': '8.907034800', 'ground_storey_height': '3.421088191', 'upper_storey_height': '2.962847194', 'storeys': '3', 'door_width': '1.931044410', 'door_height': '2.612259488', 'door_local_x': '0.000000000', 'door_local_z': '4.453517400', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=298
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
