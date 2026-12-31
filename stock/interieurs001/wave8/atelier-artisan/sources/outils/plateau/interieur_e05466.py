"""E05466 — Atelier des coffrets ajourés ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E05466', 'entrance_id': '105466', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+09', 'plan_x': '-859.680000000', 'plan_z': '2608.480000000', 'game_x': '1974.319946289', 'game_y': '0.859999955', 'game_z': '2390.479980469', 'angle_rad': '0.422020614', 'sx': '0.995555578', 'sy': '1.081333280', 'sz': '1.205172403', 'threshold_x': '1971.792488098', 'threshold_z': '2396.109084473', 'outward_x': '-0.409604620', 'outward_z': '0.912263150', 'shell_width': '16.566044822', 'shell_depth': '12.340965407', 'ground_storey_height': '4.140425128', 'upper_storey_height': '3.362946500', 'storeys': '2', 'door_width': '2.249955607', 'door_height': '2.965015853', 'door_local_x': '0.000000000', 'door_local_z': '6.170482703', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=56
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
