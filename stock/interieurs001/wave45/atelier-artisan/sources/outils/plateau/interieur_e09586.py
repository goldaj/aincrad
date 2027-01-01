"""E09586 — Maison-atelier de montage des petites boîtes à fils à deux plateaux ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E09586', 'entrance_id': '109586', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+12', 'plan_x': '1112.800000000', 'plan_z': '3290.470000000', 'game_x': '3946.800048828', 'game_y': '0.010000000', 'game_z': '3072.469970703', 'angle_rad': '2.545388184', 'sx': '0.808333350', 'sy': '1.077151775', 'sz': '0.844827575', 'threshold_x': '3944.371245728', 'threshold_z': '3068.890722961', 'outward_x': '-0.561505827', 'outward_z': '-0.827472783', 'shell_width': '13.450666945', 'shell_depth': '8.651034365', 'ground_storey_height': '4.124414148', 'upper_storey_height': '3.349942021', 'storeys': '2', 'door_width': '1.826833371', 'door_height': '2.953550168', 'door_local_x': '0.000000000', 'door_local_z': '4.325517183', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=366
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
