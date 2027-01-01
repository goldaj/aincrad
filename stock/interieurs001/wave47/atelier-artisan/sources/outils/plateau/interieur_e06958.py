"""E06958 — Maison-atelier de montage des carnets à trois onglets latéraux ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E06958', 'entrance_id': '106958', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+10', 'plan_x': '-1741.640000000', 'plan_z': '2854.730000000', 'game_x': '1092.359985352', 'game_y': '0.553080022', 'game_z': '2636.729980469', 'angle_rad': '0.654149419', 'sx': '0.731111109', 'sy': '0.997295022', 'sz': '1.157758617', 'threshold_x': '1088.753057251', 'threshold_z': '2641.434019470', 'outward_x': '-0.608484472', 'outward_z': '0.793565780', 'shell_width': '12.165688851', 'shell_depth': '11.855448241', 'ground_storey_height': '3.818642639', 'upper_storey_height': '3.101587518', 'storeys': '2', 'door_width': '1.652311106', 'door_height': '2.734582950', 'door_local_x': '0.000000000', 'door_local_z': '5.927724121', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=203
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
