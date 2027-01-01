"""E05957 — Maison-atelier de montage de petits pots à anse haute décalée ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E05957', 'entrance_id': '105957', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+09', 'plan_x': '-2057.140000000', 'plan_z': '2688.240000000', 'game_x': '776.859985352', 'game_y': '0.759999990', 'game_z': '2470.239990234', 'angle_rad': '2.881887653', 'sx': '0.864999977', 'sy': '1.046465755', 'sz': '1.082758649', 'threshold_x': '775.436382294', 'threshold_z': '2464.882170410', 'outward_x': '-0.256795456', 'outward_z': '-0.966465775', 'shell_width': '14.393599613', 'shell_depth': '11.087448568', 'ground_storey_height': '3.910642525', 'upper_storey_height': '3.254508497', 'storeys': '3', 'door_width': '1.954899947', 'door_height': '2.869409099', 'door_local_x': '0.000000000', 'door_local_z': '5.543724284', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=117
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
