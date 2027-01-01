"""E08872 — Maison-atelier de montage des petites broches à trois feuilles ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E08872', 'entrance_id': '108872', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+11', 'plan_x': '-988.310000000', 'plan_z': '3188.550000000', 'game_x': '1845.689941406', 'game_y': '0.140000001', 'game_z': '2970.550048828', 'angle_rad': '0.463733963', 'sx': '1.442777789', 'sy': '1.046832800', 'sz': '1.243965503', 'threshold_x': '1842.841099854', 'threshold_z': '2976.246502075', 'outward_x': '-0.447290832', 'outward_z': '0.894388569', 'shell_width': '24.007822415', 'shell_depth': '12.738206748', 'ground_storey_height': '3.759176584', 'upper_storey_height': '3.255650008', 'storeys': '3', 'door_width': '3.260677804', 'door_height': '2.870415537', 'door_local_x': '0.000000000', 'door_local_z': '6.369103374', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=320
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
