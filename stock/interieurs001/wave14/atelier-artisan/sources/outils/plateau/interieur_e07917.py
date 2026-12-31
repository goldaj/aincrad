"""E07917 — Atelier des bourses à boucle latérale ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E07917', 'entrance_id': '107917', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+10', 'plan_x': '-940.230000000', 'plan_z': '3026.520000000', 'game_x': '1893.770019531', 'game_y': '0.335920006', 'game_z': '2808.520019531', 'angle_rad': '3.016627080', 'sx': '0.703888916', 'sy': '1.087322235', 'sz': '1.055172419', 'threshold_x': '1893.096651001', 'threshold_z': '2803.159665527', 'outward_x': '-0.124640576', 'outward_z': '-0.992201959', 'shell_width': '11.712711559', 'shell_depth': '10.804965567', 'ground_storey_height': '3.904574146', 'upper_storey_height': '3.381572151', 'storeys': '3', 'door_width': '1.590788950', 'door_height': '2.981437569', 'door_local_x': '0.000000000', 'door_local_z': '5.402482783', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=291
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
