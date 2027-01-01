"""E08904 — Maison-atelier de montage des broches à trois feuilles fines ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E08904', 'entrance_id': '108904', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+11', 'plan_x': '-2020.210000000', 'plan_z': '3193.070000000', 'game_x': '813.789978027', 'game_y': '0.129999995', 'game_z': '2975.070068359', 'angle_rad': '-0.538783157', 'sx': '0.841111113', 'sy': '1.090681672', 'sz': '0.962931045', 'threshold_x': '816.319627228', 'threshold_z': '2979.301831055', 'outward_x': '0.513091914', 'outward_z': '0.858333669', 'shell_width': '13.996088927', 'shell_depth': '9.860413903', 'ground_storey_height': '4.176220122', 'upper_storey_height': '3.392020000', 'storeys': '2', 'door_width': '1.900911116', 'door_height': '2.990649145', 'door_local_x': '0.000000000', 'door_local_z': '4.930206952', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=341
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
