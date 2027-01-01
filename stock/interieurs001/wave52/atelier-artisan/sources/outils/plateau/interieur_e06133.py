"""E06133 — Maison-atelier de petites cloches de comptoir à bouton ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E06133', 'entrance_id': '106133', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+12_+09', 'plan_x': '443.510000000', 'plan_z': '2716.290000000', 'game_x': '3277.510009766', 'game_y': '0.719999969', 'game_z': '2498.290039062', 'angle_rad': '-2.475749543', 'sx': '1.211666632', 'sy': '1.086131334', 'sz': '1.154310372', 'threshold_x': '3281.160791626', 'threshold_z': '2493.642382812', 'outward_x': '0.617722371', 'outward_z': '-0.786396257', 'shell_width': '20.162132752', 'shell_depth': '11.820138207', 'ground_storey_height': '4.158796879', 'upper_storey_height': '3.377868450', 'storeys': '2', 'door_width': '2.738366588', 'door_height': '2.978172119', 'door_local_x': '0.000000000', 'door_local_z': '5.910069104', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=77
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
