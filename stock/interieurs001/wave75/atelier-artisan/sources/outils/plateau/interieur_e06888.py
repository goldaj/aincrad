"""E06888 — Maison-atelier de cahiers à couverture barrée et insigne en trois traits ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E06888', 'entrance_id': '106888', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+10', 'plan_x': '-1924.520000000', 'plan_z': '2842.810000000', 'game_x': '909.479980469', 'game_y': '0.569999993', 'game_z': '2624.810058594', 'angle_rad': '2.871590237', 'sx': '1.005555581', 'sy': '0.998791873', 'sz': '0.863793084', 'threshold_x': '908.300318146', 'threshold_z': '2620.547668457', 'outward_x': '-0.266733765', 'outward_z': '-0.963770252', 'shell_width': '16.732444868', 'shell_depth': '8.845241178', 'ground_storey_height': '3.586661618', 'upper_storey_height': '3.106242726', 'storeys': '3', 'door_width': '2.272555613', 'door_height': '2.738687317', 'door_local_x': '0.000000000', 'door_local_z': '4.422620589', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=133
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
