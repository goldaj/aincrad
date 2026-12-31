"""E07891 — Atelier des pochettes de cartes ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E07891', 'entrance_id': '107891', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+10_+10', 'plan_x': '-262.220000000', 'plan_z': '3022.870000000', 'game_x': '2571.780029297', 'game_y': '0.340519994', 'game_z': '2804.870117188', 'angle_rad': '0.324980294', 'sx': '1.313333350', 'sy': '0.993581533', 'sz': '1.266379344', 'threshold_x': '2569.709796143', 'threshold_z': '2811.014594727', 'outward_x': '-0.319290112', 'outward_z': '0.947657018', 'shell_width': '21.853866952', 'shell_depth': '12.967724479', 'ground_storey_height': '4.005127161', 'upper_storey_height': '3.090038569', 'storeys': '2', 'door_width': '2.968133372', 'door_height': '2.724400565', 'door_local_x': '0.000000000', 'door_local_z': '6.483862240', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=166
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
