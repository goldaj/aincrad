"""E08133 — Maison-atelier de fabrication des jardinières à rampe de tiges ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E08133', 'entrance_id': '108133', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+11', 'plan_x': '714.850000000', 'plan_z': '3067.560000000', 'game_x': '3548.850097656', 'game_y': '0.289999992', 'game_z': '2849.560058594', 'angle_rad': '-0.205599788', 'sx': '1.153888844', 'sy': '1.083812594', 'sz': '0.957758595', 'threshold_x': '3549.851214294', 'threshold_z': '2854.360503845', 'outward_x': '0.204154352', 'outward_z': '0.978938711', 'shell_width': '19.200710368', 'shell_depth': '9.807448014', 'ground_storey_height': '4.050207665', 'upper_storey_height': '3.370657169', 'storeys': '3', 'door_width': '2.607788788', 'door_height': '2.971814134', 'door_local_x': '0.000000000', 'door_local_z': '4.903724007', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=269
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
