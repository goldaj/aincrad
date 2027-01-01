"""E08680 — Maison-atelier de petites gaines à bride ajourée ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E08680', 'entrance_id': '108680', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+11', 'plan_x': '-1359.330000000', 'plan_z': '3159.780000000', 'game_x': '1474.670043945', 'game_y': '0.170000002', 'game_z': '2941.780029297', 'angle_rad': '-0.310319551', 'sx': '1.134444404', 'sy': '1.078424454', 'sz': '1.099137909', 'threshold_x': '1476.388500214', 'threshold_z': '2947.138819580', 'outward_x': '0.305362940', 'outward_z': '0.952236040', 'shell_width': '18.877154881', 'shell_depth': '11.255172188', 'ground_storey_height': '3.872622213', 'upper_storey_height': '3.353900051', 'storeys': '3', 'door_width': '2.563844353', 'door_height': '2.957039852', 'door_local_x': '0.000000000', 'door_local_z': '5.627586094', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=278
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
