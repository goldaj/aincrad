"""E06920 — Atelier des franges nouées de voyage ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E06920', 'entrance_id': '106920', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+10', 'plan_x': '-2117.240000000', 'plan_z': '2848.560000000', 'game_x': '716.760009766', 'game_y': '0.560000002', 'game_z': '2630.560058594', 'angle_rad': '3.080331592', 'sx': '1.088888849', 'sy': '1.036641836', 'sz': '1.026724158', 'threshold_x': '716.438172340', 'threshold_z': '2625.313092041', 'outward_x': '-0.061222750', 'outward_z': '-0.998124128', 'shell_width': '18.119110440', 'shell_depth': '10.513655375', 'ground_storey_height': '3.969301591', 'upper_storey_height': '3.223956110', 'storeys': '2', 'door_width': '2.460888798', 'door_height': '2.842471915', 'door_local_x': '0.000000000', 'door_local_z': '5.256827687', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=143
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
