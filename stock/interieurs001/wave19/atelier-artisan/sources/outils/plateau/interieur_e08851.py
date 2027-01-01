"""E08851 — Atelier des pièces de cuir pour poignées cousues ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E08851', 'entrance_id': '108851', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+11', 'plan_x': '-1447.070000000', 'plan_z': '3185.310000000', 'game_x': '1386.930053711', 'game_y': '0.140760005', 'game_z': '2967.310058594', 'angle_rad': '-0.333183351', 'sx': '1.278888931', 'sy': '0.994205713', 'sz': '1.168103462', 'threshold_x': '1388.886056061', 'threshold_z': '2972.961846313', 'outward_x': '0.327052967', 'outward_z': '0.945006009', 'shell_width': '21.280711817', 'shell_depth': '11.961379456', 'ground_storey_height': '4.007643230', 'upper_storey_height': '3.091979768', 'storeys': '2', 'door_width': '2.890288985', 'door_height': '2.726112066', 'door_local_x': '0.000000000', 'door_local_z': '5.980689728', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=266
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
