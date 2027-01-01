"""E05647 — Maison-atelier de bougeoirs à patte arquée ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E05647', 'entrance_id': '105647', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+09', 'plan_x': '-1178.120000000', 'plan_z': '2637.590000000', 'game_x': '1655.880004883', 'game_y': '0.819999993', 'game_z': '2419.590087891', 'angle_rad': '0.117635185', 'sx': '0.768333362', 'sy': '1.072477102', 'sz': '0.937931019', 'threshold_x': '1655.316398315', 'threshold_z': '2424.359106445', 'outward_x': '-0.117364066', 'outward_z': '0.993088957', 'shell_width': '12.785067136', 'shell_depth': '9.604413639', 'ground_storey_height': '4.007846931', 'upper_storey_height': '3.335403788', 'storeys': '3', 'door_width': '1.736433397', 'door_height': '2.940732214', 'door_local_x': '0.000000000', 'door_local_z': '4.802206820', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=54
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
