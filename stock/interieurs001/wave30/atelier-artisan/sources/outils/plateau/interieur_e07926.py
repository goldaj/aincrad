"""E07926 — Maison-atelier de montage des porte-notes à deux supports ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E07926', 'entrance_id': '107926', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+10', 'plan_x': '594.350000000', 'plan_z': '3028.460000000', 'game_x': '3428.350097656', 'game_y': '0.329999983', 'game_z': '2810.459960938', 'angle_rad': '-0.139451808', 'sx': '0.712222207', 'sy': '1.105597734', 'sz': '0.906896527', 'threshold_x': '3428.995519028', 'threshold_z': '2815.058195496', 'outward_x': '0.139000265', 'outward_z': '0.990292344', 'shell_width': '11.851377528', 'shell_depth': '9.286620440', 'ground_storey_height': '4.131618734', 'upper_storey_height': '3.438408954', 'storeys': '3', 'door_width': '1.609622188', 'door_height': '3.031548988', 'door_local_x': '0.000000000', 'door_local_z': '4.643310220', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=223
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
