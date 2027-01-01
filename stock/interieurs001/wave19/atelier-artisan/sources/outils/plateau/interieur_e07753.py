"""E07753 — Atelier des supports de registre à double volet ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E07753', 'entrance_id': '107753', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+09_+10', 'plan_x': '-452.740000000', 'plan_z': '2996.860000000', 'game_x': '2381.260009766', 'game_y': '0.370000005', 'game_z': '2778.860107422', 'angle_rad': '-2.738421587', 'sx': '0.966111107', 'sy': '1.123088717', 'sz': '0.967241350', 'threshold_x': '2383.202971344', 'threshold_z': '2774.304897766', 'outward_x': '0.392337125', 'outward_z': '-0.919821494', 'shell_width': '16.076088825', 'shell_depth': '9.904551419', 'ground_storey_height': '4.033011584', 'upper_storey_height': '3.492805911', 'storeys': '3', 'door_width': '2.183411102', 'door_height': '3.079509263', 'door_local_x': '0.000000000', 'door_local_z': '4.952275710', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=244
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
