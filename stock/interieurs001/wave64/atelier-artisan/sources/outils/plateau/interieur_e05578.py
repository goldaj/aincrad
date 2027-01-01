"""E05578 — Maison-atelier de tournage de petites colonnes à deux renflements asymétriques ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E05578', 'entrance_id': '105578', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+16_+09', 'plan_x': '1287.010000000', 'plan_z': '2625.710000000', 'game_x': '4121.009765625', 'game_y': '0.829999983', 'game_z': '2407.709960938', 'angle_rad': '-0.179768919', 'sx': '1.331666649', 'sy': '1.033354402', 'sz': '0.931896536', 'threshold_x': '4121.862886505', 'threshold_z': '2412.404381714', 'outward_x': '0.178802221', 'outward_z': '0.983885037', 'shell_width': '22.158933040', 'shell_depth': '9.542620534', 'ground_storey_height': '3.861645399', 'upper_storey_height': '3.213732189', 'storeys': '3', 'door_width': '3.009566627', 'door_height': '2.833457769', 'door_local_x': '0.000000000', 'door_local_z': '4.771310267', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=71
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
