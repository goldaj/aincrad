"""E09129 — Maison-atelier de petits étuis à fermoir et double bride croisée ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E09129', 'entrance_id': '109129', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+09_+11', 'plan_x': '-277.940000000', 'plan_z': '3226.530000000', 'game_x': '2556.060058594', 'game_y': '0.089999996', 'game_z': '3008.530029297', 'angle_rad': '-2.751511570', 'sx': '1.167222267', 'sy': '1.093261480', 'sz': '0.848275843', 'threshold_x': '2557.711608124', 'threshold_z': '3004.513123779', 'outward_x': '0.380263409', 'outward_z': '-0.924878230', 'shell_width': '19.422578530', 'shell_depth': '8.686344637', 'ground_storey_height': '3.925901976', 'upper_storey_height': '3.400043204', 'storeys': '3', 'door_width': '2.637922324', 'door_height': '2.997722979', 'door_local_x': '0.000000000', 'door_local_z': '4.343172318', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=242
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
