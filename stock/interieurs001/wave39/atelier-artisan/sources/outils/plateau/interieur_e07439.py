"""E07439 — Maison-atelier de montage des petits supports de plantes à double arceau ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E07439', 'entrance_id': '107439', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+10', 'plan_x': '1954.990000000', 'plan_z': '2937.160000000', 'game_x': '4788.990234375', 'game_y': '0.449999988', 'game_z': '2719.159912109', 'angle_rad': '0.243647960', 'sx': '1.090555548', 'sy': '0.931675017', 'sz': '1.214655189', 'threshold_x': '4787.489926910', 'threshold_z': '2725.195263672', 'outward_x': '-0.241244439', 'outward_z': '0.970464384', 'shell_width': '18.146844315', 'shell_depth': '12.438069138', 'ground_storey_height': '3.755581993', 'upper_storey_height': '2.897509302', 'storeys': '2', 'door_width': '2.464655538', 'door_height': '2.554652896', 'door_local_x': '0.000000000', 'door_local_z': '6.219034569', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=232
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
