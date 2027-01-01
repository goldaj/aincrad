"""E06006 — Maison-atelier de pose de charnières de coffret décoratives ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E06006', 'entrance_id': '106006', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+09', 'plan_x': '1166.000000000', 'plan_z': '2695.240000000', 'game_x': '4000.000000000', 'game_y': '0.750000000', 'game_z': '2477.239990234', 'angle_rad': '-0.095818577', 'sx': '0.898333338', 'sy': '0.927671909', 'sz': '1.142241434', 'threshold_x': '4000.559516373', 'threshold_z': '2483.061439819', 'outward_x': '0.095672023', 'outward_z': '0.995412911', 'shell_width': '14.948266749', 'shell_depth': '11.696552285', 'ground_storey_height': '3.331269826', 'upper_storey_height': '2.885059638', 'storeys': '3', 'door_width': '2.030233344', 'door_height': '2.543676375', 'door_local_x': '0.000000000', 'door_local_z': '5.848276143', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=133
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
