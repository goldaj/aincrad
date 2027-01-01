"""E09624 — Maison-atelier de fabrication de nécessaires de toilette ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E09624', 'entrance_id': '109624', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+12', 'plan_x': '1023.040000000', 'plan_z': '3295.780000000', 'game_x': '3857.040039062', 'game_y': '0.000000000', 'game_z': '3077.780029297', 'angle_rad': '2.548878834', 'sx': '1.391666688', 'sy': '0.954440773', 'sz': '0.966379296', 'threshold_x': '3854.276094055', 'threshold_z': '3073.676135254', 'outward_x': '-0.558613994', 'outward_z': '-0.829427758', 'shell_width': '23.157333687', 'shell_depth': '9.895723990', 'ground_storey_height': '3.847350754', 'upper_storey_height': '2.968310803', 'storeys': '2', 'door_width': '3.145166715', 'door_height': '2.617076598', 'door_local_x': '0.000000000', 'door_local_z': '4.947861995', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=318
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
