"""E06018 — Maison-atelier de chandeliers à trois coupelles sur un axe incliné ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E06018', 'entrance_id': '106018', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+09', 'plan_x': '-2100.660000000', 'plan_z': '2697.770000000', 'game_x': '733.340026855', 'game_y': '0.740920007', 'game_z': '2479.770019531', 'angle_rad': '-0.171565864', 'sx': '1.186666644', 'sy': '0.926140368', 'sz': '0.841379291', 'threshold_x': '734.075488510', 'threshold_z': '2484.014636230', 'outward_x': '0.170725432', 'outward_z': '0.985318642', 'shell_width': '19.746132953', 'shell_depth': '8.615723944', 'ground_storey_height': '3.460986555', 'upper_storey_height': '2.880296544', 'storeys': '3', 'door_width': '2.681866615', 'door_height': '2.539476889', 'door_local_x': '0.000000000', 'door_local_z': '4.307861972', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=59
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
