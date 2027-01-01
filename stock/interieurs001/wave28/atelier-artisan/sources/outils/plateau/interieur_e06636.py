"""E06636 — Maison-atelier de préparation des dessous de verre de tissu ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E06636', 'entrance_id': '106636', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+10', 'plan_x': '-1361.750000000', 'plan_z': '2800.030000000', 'game_x': '1472.250000000', 'game_y': '0.620000005', 'game_z': '2582.030029297', 'angle_rad': '-2.799682644', 'sx': '0.968333310', 'sy': '1.024977326', 'sz': '1.135344882', 'threshold_x': '1474.199012604', 'threshold_z': '2576.553541260', 'outward_x': '0.335287153', 'outward_z': '-0.942115983', 'shell_width': '16.113066280', 'shell_depth': '11.625931593', 'ground_storey_height': '3.830340269', 'upper_storey_height': '3.187679485', 'storeys': '3', 'door_width': '2.188433281', 'door_height': '2.810487829', 'door_local_x': '0.000000000', 'door_local_z': '5.812965796', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=161
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
