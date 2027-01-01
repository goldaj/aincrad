"""E06428 — Maison-atelier de tasses à anneau latéral et grain au bord ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E06428', 'entrance_id': '106428', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+09', 'plan_x': '-2220.850000000', 'plan_z': '2765.810000000', 'game_x': '613.150024414', 'game_y': '0.659999967', 'game_z': '2547.810058594', 'angle_rad': '-2.785545483', 'sx': '1.403888887', 'sy': '0.999969006', 'sz': '1.114655122', 'threshold_x': '615.139337158', 'threshold_z': '2542.460958252', 'outward_x': '0.348572051', 'outward_z': '-0.937281988', 'shell_width': '23.360711083', 'shell_depth': '11.414068453', 'ground_storey_height': '3.590888699', 'upper_storey_height': '3.109903607', 'storeys': '3', 'door_width': '3.172788885', 'door_height': '2.741915013', 'door_local_x': '0.000000000', 'door_local_z': '5.707034226', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=103
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
