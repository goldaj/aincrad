"""E09322 — Disques de jeu à motifs gravés ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E09322', 'entrance_id': '109322', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+11', 'plan_x': '2074.250000000', 'plan_z': '3253.770000000', 'game_x': '4908.250000000', 'game_y': '0.056919999', 'game_z': '3035.770019531', 'angle_rad': '-0.418180894', 'sx': '0.766111116', 'sy': '1.008853078', 'sz': '1.263793097', 'threshold_x': '4910.877711182', 'threshold_z': '3041.683061523', 'outward_x': '0.406098774', 'outward_z': '0.913829189', 'shell_width': '12.748088976', 'shell_depth': '12.941241309', 'ground_storey_height': '4.066686757', 'upper_storey_height': '3.137533072', 'storeys': '2', 'door_width': '1.731411123', 'door_height': '2.766275140', 'door_local_x': '0.000000000', 'door_local_z': '6.470620655', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=274
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
