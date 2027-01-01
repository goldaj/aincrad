"""E09481 — Maison-atelier de sculpture de petites tortues décoratives ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E09481', 'entrance_id': '109481', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+11', 'plan_x': '843.770000000', 'plan_z': '3275.680000000', 'game_x': '3677.770019531', 'game_y': '0.029279999', 'game_z': '3057.679931641', 'angle_rad': '2.552893109', 'sx': '0.846111127', 'sy': '1.007922530', 'sz': '0.945689664', 'threshold_x': '3675.081392212', 'threshold_z': '3053.653074341', 'outward_x': '-0.555279952', 'outward_z': '-0.831663499', 'shell_width': '14.079289159', 'shell_depth': '9.683862158', 'ground_storey_height': '4.062935719', 'upper_storey_height': '3.134639069', 'storeys': '2', 'door_width': '1.912211148', 'door_height': '2.763723578', 'door_local_x': '0.000000000', 'door_local_z': '4.841931079', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=336
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
