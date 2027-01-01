"""E09891 — Maison-atelier de fabrication des petites maquettes de pavillon à quatre piliers ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E09891', 'entrance_id': '109891', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+20_+12', 'plan_x': '2487.860000000', 'plan_z': '3338.020000000', 'game_x': '5321.859863281', 'game_y': '-0.049999997', 'game_z': '3120.020019531', 'angle_rad': '0.599695110', 'sx': '1.418333358', 'sy': '1.154396653', 'sz': '1.081896577', 'threshold_x': '5318.733527222', 'threshold_z': '3124.592763062', 'outward_x': '-0.564390811', 'outward_z': '0.825507730', 'shell_width': '23.601067069', 'shell_depth': '11.078620952', 'ground_storey_height': '4.145438382', 'upper_storey_height': '3.590173591', 'storeys': '3', 'door_width': '3.205433388', 'door_height': '3.165355623', 'door_local_x': '0.000000000', 'door_local_z': '5.539310476', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=413
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
