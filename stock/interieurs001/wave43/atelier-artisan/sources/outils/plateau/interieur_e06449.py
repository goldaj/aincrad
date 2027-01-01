"""E06449 — Maison-atelier de couture des petits coussins à nœud d’angle ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E06449', 'entrance_id': '106449', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+05_+09', 'plan_x': '-1310.190000000', 'plan_z': '2768.890000000', 'game_x': '1523.810058594', 'game_y': '0.659999967', 'game_z': '2550.889892578', 'angle_rad': '2.799159070', 'sx': '1.252777805', 'sy': '0.973255515', 'sz': '1.265517191', 'threshold_x': '1521.634386902', 'threshold_z': '2544.786639404', 'outward_x': '-0.335780375', 'outward_z': '-0.941940306', 'shell_width': '20.846222681', 'shell_depth': '12.958896036', 'ground_storey_height': '3.494960555', 'upper_storey_height': '3.026824652', 'storeys': '3', 'door_width': '2.831277840', 'door_height': '2.668666622', 'door_local_x': '0.000000000', 'door_local_z': '6.479448018', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=146
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
