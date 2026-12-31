"""E07263 — Plateaux pliants de jeu ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E07263', 'entrance_id': '107263', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+01_+10', 'plan_x': '-2417.730000000', 'plan_z': '2909.870000000', 'game_x': '416.269989014', 'game_y': '0.479999989', 'game_z': '2691.870117188', 'angle_rad': '0.321838716', 'sx': '0.986666655', 'sy': '1.031174302', 'sz': '1.179310359', 'threshold_x': '414.360078888', 'threshold_z': '2697.598164063', 'outward_x': '-0.316311403', 'outward_z': '0.948655415', 'shell_width': '16.418133140', 'shell_depth': '12.076138073', 'ground_storey_height': '3.702946919', 'upper_storey_height': '3.206952080', 'storeys': '3', 'door_width': '2.229866640', 'door_height': '2.827479936', 'door_local_x': '0.000000000', 'door_local_z': '6.038069037', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=228
ROLE_INDEX=31
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
