"""E09837 — Maison-atelier de boîtes à laine et petit enrouleur ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E09837', 'entrance_id': '109837', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+12', 'plan_x': '1210.210000000', 'plan_z': '3328.210000000', 'game_x': '4044.209960938', 'game_y': '-0.039999999', 'game_z': '3110.209960938', 'angle_rad': '-2.787988970', 'sx': '1.328888930', 'sy': '1.069253087', 'sz': '0.956896542', 'threshold_x': '4045.906497955', 'threshold_z': '3105.613766479', 'outward_x': '0.346280776', 'outward_z': '-0.938130921', 'shell_width': '22.112711802', 'shell_depth': '9.798620586', 'ground_storey_height': '3.995798786', 'upper_storey_height': '3.325377101', 'storeys': '3', 'door_width': '3.003288983', 'door_height': '2.931891965', 'door_local_x': '0.000000000', 'door_local_z': '4.899310293', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=326
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
