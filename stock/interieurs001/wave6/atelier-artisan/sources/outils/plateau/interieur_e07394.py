"""E07394 — Pots de miel des ruchers ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E07394', 'entrance_id': '107394', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+12_+10', 'plan_x': '400.910000000', 'plan_z': '2931.820000000', 'game_x': '3234.909912109', 'game_y': '0.459999979', 'game_z': '2713.820068359', 'angle_rad': '-0.419926221', 'sx': '1.228333381', 'sy': '1.044423103', 'sz': '0.847413780', 'threshold_x': '3236.678793945', 'threshold_z': '2717.781871338', 'outward_x': '0.407693086', 'outward_z': '0.913119022', 'shell_width': '20.439467461', 'shell_depth': '8.677517108', 'ground_storey_height': '3.903009137', 'upper_storey_height': '3.248155851', 'storeys': '3', 'door_width': '2.776033441', 'door_height': '2.863808149', 'door_local_x': '0.000000000', 'door_local_z': '4.338758554', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=165
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
