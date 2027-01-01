"""E09418 — Maison-atelier de montage des petits modèles de cloches sur portique ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E09418', 'entrance_id': '109418', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+11', 'plan_x': '1205.280000000', 'plan_z': '3267.110000000', 'game_x': '4039.280029297', 'game_y': '0.039999999', 'game_z': '3049.110107422', 'angle_rad': '0.385019612', 'sx': '1.236111148', 'sy': '1.017374873', 'sz': '1.242241347', 'threshold_x': '4036.891253815', 'threshold_z': '3055.004754028', 'outward_x': '-0.375577313', 'outward_z': '0.926791067', 'shell_width': '20.568889499', 'shell_depth': '12.720551390', 'ground_storey_height': '4.101038114', 'upper_storey_height': '3.164035856', 'storeys': '2', 'door_width': '2.793611194', 'door_height': '2.789641902', 'door_local_x': '0.000000000', 'door_local_z': '6.360275695', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=284
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
