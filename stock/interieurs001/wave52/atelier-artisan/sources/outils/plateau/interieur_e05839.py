"""E05839 — Maison-atelier de bougeoirs à poignée en C ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E05839', 'entrance_id': '105839', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+09', 'plan_x': '-864.860000000', 'plan_z': '2669.210000000', 'game_x': '1969.140014648', 'game_y': '0.779999971', 'game_z': '2451.209960938', 'angle_rad': '-2.696184642', 'sx': '1.270000020', 'sy': '1.118862510', 'sz': '1.227586215', 'threshold_x': '1971.847861023', 'threshold_z': '2445.537939453', 'outward_x': '0.430826120', 'outward_z': '-0.902434958', 'shell_width': '21.132800328', 'shell_depth': '12.570482840', 'ground_storey_height': '4.017835272', 'upper_storey_height': '3.479662405', 'storeys': '3', 'door_width': '2.870200045', 'door_height': '3.067921002', 'door_local_x': '0.000000000', 'door_local_z': '6.285241420', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=52
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
