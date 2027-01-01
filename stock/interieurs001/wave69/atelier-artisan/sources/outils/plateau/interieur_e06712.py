"""E06712 — Maison-atelier de plats à pied conique et quatre grains de bord ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E06712', 'entrance_id': '106712', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+10', 'plan_x': '-1442.770000000', 'plan_z': '2811.470000000', 'game_x': '1391.229980469', 'game_y': '0.610000014', 'game_z': '2593.469970703', 'angle_rad': '0.360061427', 'sx': '1.366111124', 'sy': '1.122061372', 'sz': '0.969827614', 'threshold_x': '1389.480471191', 'threshold_z': '2598.117075195', 'outward_x': '-0.352331722', 'outward_z': '0.935875183', 'shell_width': '22.732089104', 'shell_depth': '9.931034764', 'ground_storey_height': '4.193143346', 'upper_storey_height': '3.489610866', 'storeys': '3', 'door_width': '3.087411140', 'door_height': '3.076692281', 'door_local_x': '0.000000000', 'door_local_z': '4.965517382', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=107
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
