"""E05523 — Atelier des artisans de petites boîtes à rivets ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E05523', 'entrance_id': '105523', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+09', 'plan_x': '-1176.890000000', 'plan_z': '2616.900000000', 'game_x': '1657.109985352', 'game_y': '0.844399989', 'game_z': '2398.899902344', 'angle_rad': '-3.003711641', 'sx': '0.771666674', 'sy': '0.958850086', 'sz': '1.007758626', 'threshold_x': '1657.819161301', 'threshold_z': '2393.789146729', 'outward_x': '0.137444547', 'outward_z': '-0.990509463', 'shell_width': '12.840533448', 'shell_depth': '10.319448335', 'ground_storey_height': '3.865124696', 'upper_storey_height': '2.982023767', 'storeys': '2', 'door_width': '1.743966682', 'door_height': '2.629166935', 'door_local_x': '0.000000000', 'door_local_z': '5.159724168', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=124
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
