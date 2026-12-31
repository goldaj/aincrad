"""E05787 — Atelier des boutons de tiroir en bois ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E05787', 'entrance_id': '105787', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+09', 'plan_x': '-839.680000000', 'plan_z': '2661.170000000', 'game_x': '1994.319946289', 'game_y': '0.789999962', 'game_z': '2443.169921875', 'angle_rad': '-2.743832118', 'sx': '1.138888882', 'sy': '0.937469184', 'sz': '0.873275879', 'threshold_x': '1996.051875916', 'threshold_z': '2439.047810364', 'outward_x': '0.387354684', 'outward_z': '-0.921930772', 'shell_width': '18.951111001', 'shell_depth': '8.942345004', 'ground_storey_height': '3.503322342', 'upper_storey_height': '2.915529163', 'storeys': '3', 'door_width': '2.573888874', 'door_height': '2.570540504', 'door_local_x': '0.000000000', 'door_local_z': '4.471172502', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=86
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
