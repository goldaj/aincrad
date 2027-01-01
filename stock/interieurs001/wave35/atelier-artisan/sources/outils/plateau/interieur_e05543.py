"""E05543 — Maison-atelier de montage des petits tirants de meuble à traverse courbe ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E05543', 'entrance_id': '105543', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+11_+09', 'plan_x': '208.980000000', 'plan_z': '2619.640000000', 'game_x': '3042.979980469', 'game_y': '0.839999974', 'game_z': '2401.639892578', 'angle_rad': '-0.492357389', 'sx': '1.273888842', 'sy': '1.090694666', 'sz': '0.827586208', 'threshold_x': '3044.982943878', 'threshold_z': '2405.373838501', 'outward_x': '0.472704580', 'outward_z': '0.881220960', 'shell_width': '21.197510330', 'shell_depth': '8.474482775', 'ground_storey_height': '3.916684545', 'upper_storey_height': '3.392060411', 'storeys': '3', 'door_width': '2.878988783', 'door_height': '2.990684774', 'door_local_x': '0.000000000', 'door_local_z': '4.237241387', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=47
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
