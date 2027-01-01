"""E06337 — Maison-atelier de tasses à anse haute et pastille latérale ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E06337', 'entrance_id': '106337', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+09', 'plan_x': '-1848.980000000', 'plan_z': '2749.840000000', 'game_x': '985.020019531', 'game_y': '0.680000007', 'game_z': '2531.840087891', 'angle_rad': '0.625525996', 'sx': '1.365555519', 'sy': '1.037503481', 'sz': '1.081896537', 'threshold_x': '981.776621704', 'threshold_z': '2536.330558777', 'outward_x': '-0.585523756', 'outward_z': '0.810655248', 'shell_width': '22.722843834', 'shell_depth': '11.078620536', 'ground_storey_height': '3.877150508', 'upper_storey_height': '3.226635826', 'storeys': '3', 'door_width': '3.086155473', 'door_height': '2.844834545', 'door_local_x': '0.000000000', 'door_local_z': '5.539310268', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=109
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
