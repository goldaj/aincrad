"""E05704 — Atelier des artisans de petites grilles de foyer ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E05704', 'entrance_id': '105704', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+09', 'plan_x': '799.490000000', 'plan_z': '2647.070000000', 'game_x': '3633.489990234', 'game_y': '0.810000002', 'game_z': '2429.070068359', 'angle_rad': '-0.510334257', 'sx': '1.083888906', 'sy': '0.937037647', 'sz': '1.127586212', 'threshold_x': '3636.310039368', 'threshold_z': '2434.107690735', 'outward_x': '0.488468940', 'outward_z': '0.872581282', 'shell_width': '18.035911393', 'shell_depth': '11.546482809', 'ground_storey_height': '3.364902190', 'upper_storey_height': '2.914187081', 'storeys': '3', 'door_width': '2.449588927', 'door_height': '2.569357227', 'door_local_x': '0.000000000', 'door_local_z': '5.773241404', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=133
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
