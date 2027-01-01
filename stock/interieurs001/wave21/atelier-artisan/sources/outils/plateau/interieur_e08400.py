"""E08400 — Maison-atelier de préparation des pains de route ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E08400', 'entrance_id': '108400', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+11', 'plan_x': '-2314.430000000', 'plan_z': '3113.630000000', 'game_x': '519.570007324', 'game_y': '0.229999989', 'game_z': '2895.629882812', 'angle_rad': '-2.804744119', 'sx': '1.001666662', 'sy': '1.018541813', 'sz': '0.832758598', 'threshold_x': '520.979229584', 'threshold_z': '2891.605776062', 'outward_x': '0.330514382', 'outward_z': '-0.943800955', 'shell_width': '16.667733252', 'shell_depth': '8.527448039', 'ground_storey_height': '3.806290755', 'upper_storey_height': '3.167665038', 'storeys': '3', 'door_width': '2.263766656', 'door_height': '2.792841651', 'door_local_x': '0.000000000', 'door_local_z': '4.263724020', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=256
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
