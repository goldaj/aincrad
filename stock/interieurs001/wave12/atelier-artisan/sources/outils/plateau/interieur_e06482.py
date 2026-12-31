"""E06482 — Atelier des étuis de coussins de voyage ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E06482', 'entrance_id': '106482', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+09', 'plan_x': '1862.910000000', 'plan_z': '2775.080000000', 'game_x': '4696.910156250', 'game_y': '0.649999976', 'game_z': '2557.080078125', 'angle_rad': '0.235095848', 'sx': '0.949444447', 'sy': '0.972906351', 'sz': '1.235344811', 'threshold_x': '4695.436842804', 'threshold_z': '2563.231056519', 'outward_x': '-0.232936198', 'outward_z': '0.972492019', 'shell_width': '15.798755605', 'shell_depth': '12.649930863', 'ground_storey_height': '3.921785501', 'upper_storey_height': '3.025738752', 'storeys': '2', 'door_width': '2.145744451', 'door_height': '2.667709215', 'door_local_x': '0.000000000', 'door_local_z': '6.324965431', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=179
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
