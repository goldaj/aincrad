"""E06366 — Atelier des petites coupes à bord relevé ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E06366', 'entrance_id': '106366', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+09', 'plan_x': '620.270000000', 'plan_z': '2755.770000000', 'game_x': '3454.270019531', 'game_y': '0.669999957', 'game_z': '2537.770019531', 'angle_rad': '0.750666088', 'sx': '0.982222234', 'sy': '0.967054784', 'sz': '0.927586185', 'threshold_x': '3451.030438538', 'threshold_z': '2541.242829285', 'outward_x': '-0.682125978', 'outward_z': '0.731234675', 'shell_width': '16.344177968', 'shell_depth': '9.498482531', 'ground_storey_height': '3.472693730', 'upper_storey_height': '3.007540379', 'storeys': '3', 'door_width': '2.219822248', 'door_height': '2.651664219', 'door_local_x': '0.000000000', 'door_local_z': '4.749241265', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=127
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
