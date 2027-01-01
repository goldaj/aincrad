"""E09492 — Atelier des suspensions de petites étoiles textiles ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E09492', 'entrance_id': '109492', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+11', 'plan_x': '-1368.160000000', 'plan_z': '3277.390000000', 'game_x': '1465.839965820', 'game_y': '0.022440000', 'game_z': '3059.389892578', 'angle_rad': '2.868274116', 'sx': '1.242777827', 'sy': '1.020792365', 'sz': '1.143103401', 'threshold_x': '1464.260159302', 'threshold_z': '3053.754452515', 'outward_x': '-0.269928272', 'outward_z': '-0.962880433', 'shell_width': '20.679823041', 'shell_depth': '11.705378823', 'ground_storey_height': '4.114814024', 'upper_storey_height': '3.174664255', 'storeys': '2', 'door_width': '2.808677889', 'door_height': '2.799012665', 'door_local_x': '0.000000000', 'door_local_z': '5.852689411', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=369
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
