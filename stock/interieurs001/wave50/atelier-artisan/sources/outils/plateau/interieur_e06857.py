"""E06857 — Maison-atelier de montage des cadres de broderie à support en A ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E06857', 'entrance_id': '106857', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+14_+10', 'plan_x': '872.660000000', 'plan_z': '2836.820000000', 'game_x': '3706.659912109', 'game_y': '0.569999993', 'game_z': '2618.820068359', 'angle_rad': '-0.523773276', 'sx': '1.011666672', 'sy': '1.018876076', 'sz': '1.172413809', 'threshold_x': '3709.662198792', 'threshold_z': '2624.018085938', 'outward_x': '0.500151115', 'outward_z': '0.865938140', 'shell_width': '16.834133427', 'shell_depth': '12.005517409', 'ground_storey_height': '3.807539895', 'upper_storey_height': '3.168704596', 'storeys': '3', 'door_width': '2.286366679', 'door_height': '2.793758200', 'door_local_x': '0.000000000', 'door_local_z': '6.002758704', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=177
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
