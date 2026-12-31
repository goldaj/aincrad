"""E08199 — Tentures des chambres hautes ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E08199', 'entrance_id': '108199', 'model': 'Rue2', 'bank': 'ville', 'role_hint': 'Drap', 'roof': 'pots', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+11', 'plan_x': '1249.410000000', 'plan_z': '3080.240000000', 'game_x': '4083.409912109', 'game_y': '0.269999981', 'game_z': '2862.239990234', 'angle_rad': '-0.213279238', 'sx': '1.347222272', 'sy': '0.997985482', 'sz': '0.851724140', 'threshold_x': '4084.332950897', 'threshold_z': '2866.502010498', 'outward_x': '0.211665969', 'outward_z': '0.977342068', 'shell_width': '22.417778611', 'shell_depth': '8.721655194', 'ground_storey_height': '3.814300513', 'upper_storey_height': '3.103734850', 'storeys': '2', 'door_width': '2.503138982', 'door_height': '2.663623252', 'door_local_x': '0.000000000', 'door_local_z': '4.360827597', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=249
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
