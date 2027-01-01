"""E05624 — Maison-atelier de poignées tournées à trois filets de bois ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E05624', 'entrance_id': '105624', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+09', 'plan_x': '2321.040000000', 'plan_z': '2633.330000000', 'game_x': '5155.040039062', 'game_y': '0.828679979', 'game_z': '2415.330078125', 'angle_rad': '0.219387893', 'sx': '0.963888890', 'sy': '1.070858717', 'sz': '1.137068983', 'threshold_x': '5153.773029327', 'threshold_z': '2421.012327881', 'outward_x': '-0.217632229', 'outward_z': '0.976030846', 'shell_width': '16.039111124', 'shell_depth': '11.643586382', 'ground_storey_height': '4.001799025', 'upper_storey_height': '3.330370610', 'storeys': '3', 'door_width': '2.178388891', 'door_height': '2.936294602', 'door_local_x': '0.000000000', 'door_local_z': '5.821793191', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=117
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
