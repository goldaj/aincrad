"""E07967 — Atelier des corbeilles de bulbes compartimentés ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E07967', 'entrance_id': '107967', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+11', 'plan_x': '1277.420000000', 'plan_z': '3035.990000000', 'game_x': '4111.419921875', 'game_y': '0.319999993', 'game_z': '2817.989990234', 'angle_rad': '2.968630526', 'sx': '0.766111127', 'sy': '1.089810967', 'sz': '1.251724082', 'threshold_x': '4110.316956024', 'threshold_z': '2811.676787109', 'outward_x': '-0.172101030', 'outward_z': '-0.985079304', 'shell_width': '12.748089160', 'shell_depth': '12.817654601', 'ground_storey_height': '4.072623585', 'upper_storey_height': '3.389312109', 'storeys': '3', 'door_width': '1.731411148', 'door_height': '2.988261673', 'door_local_x': '0.000000000', 'door_local_z': '6.408827300', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=189
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
