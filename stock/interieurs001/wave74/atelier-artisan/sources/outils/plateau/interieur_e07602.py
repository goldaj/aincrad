"""E07602 — Maison-atelier de jardinières à casiers en grille de quatre cases ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E07602', 'entrance_id': '107602', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+10', 'plan_x': '1911.760000000', 'plan_z': '2967.650000000', 'game_x': '4745.759765625', 'game_y': '0.409999996', 'game_z': '2749.649902344', 'angle_rad': '0.310668609', 'sx': '1.433888858', 'sy': '1.120185733', 'sz': '1.008620681', 'threshold_x': '4744.181112976', 'threshold_z': '2754.566829834', 'outward_x': '-0.305695307', 'outward_z': '0.952129392', 'shell_width': '23.859910590', 'shell_depth': '10.328275777', 'ground_storey_height': '4.022586967', 'upper_storey_height': '3.483777629', 'storeys': '3', 'door_width': '3.240588818', 'door_height': '3.071549279', 'door_local_x': '0.000000000', 'door_local_z': '5.164137888', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=201
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
