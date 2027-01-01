"""E07582 — Maison-atelier de montage des modèles de présentoir double carte ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E07582', 'entrance_id': '107582', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+10', 'plan_x': '1347.410000000', 'plan_z': '2963.570000000', 'game_x': '4181.410156250', 'game_y': '0.417719990', 'game_z': '2745.570068359', 'angle_rad': '2.797413729', 'sx': '0.983888869', 'sy': '1.118912816', 'sz': '1.043103432', 'threshold_x': '4179.608079987', 'threshold_z': '2740.542595215', 'outward_x': '-0.337423870', 'outward_z': '-0.941352820', 'shell_width': '16.371910780', 'shell_depth': '10.681379139', 'ground_storey_height': '4.018015922', 'upper_storey_height': '3.479818858', 'storeys': '3', 'door_width': '2.223588844', 'door_height': '3.068058942', 'door_local_x': '0.000000000', 'door_local_z': '5.340689570', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=170
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
