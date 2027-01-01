"""E08001 — Maison-atelier de montage des pochettes à double passant ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E08001', 'entrance_id': '108001', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+03_+11', 'plan_x': '-1924.410000000', 'plan_z': '3043.840000000', 'game_x': '909.590026855', 'game_y': '0.316639990', 'game_z': '2825.840087891', 'angle_rad': '-2.481683651', 'sx': '0.956666640', 'sy': '0.988951981', 'sz': '0.862931059', 'threshold_x': '912.298586426', 'threshold_z': '2822.349492187', 'outward_x': '0.613044962', 'outward_z': '-0.790048021', 'shell_width': '15.918932891', 'shell_depth': '8.836414048', 'ground_storey_height': '3.695713553', 'upper_storey_height': '3.075640661', 'storeys': '3', 'door_width': '2.162066607', 'door_height': '2.711706332', 'door_local_x': '0.000000000', 'door_local_z': '4.418207024', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=278
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
