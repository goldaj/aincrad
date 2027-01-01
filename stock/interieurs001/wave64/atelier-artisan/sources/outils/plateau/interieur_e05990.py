"""E05990 — Maison-atelier de supports de coupelles à double tige ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E05990', 'entrance_id': '105990', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+09', 'plan_x': '-1698.290000000', 'plan_z': '2692.930000000', 'game_x': '1135.709960938', 'game_y': '0.750280023', 'game_z': '2474.929931641', 'angle_rad': '-2.472258915', 'sx': '0.848888883', 'sy': '1.038766503', 'sz': '0.925862063', 'threshold_x': '1138.651215210', 'threshold_z': '2471.212332153', 'outward_x': '0.620463619', 'outward_z': '-0.784235231', 'shell_width': '14.125511016', 'shell_depth': '9.480827526', 'ground_storey_height': '3.730210513', 'upper_storey_height': '3.230563825', 'storeys': '3', 'door_width': '1.918488876', 'door_height': '2.848297752', 'door_local_x': '0.000000000', 'door_local_z': '4.740413763', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=128
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
