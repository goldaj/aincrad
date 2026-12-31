"""E06831 — Atelier des rouleaux dans leurs gaines ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E06831', 'entrance_id': '106831', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+10', 'plan_x': '1846.420000000', 'plan_z': '2831.490000000', 'game_x': '4680.419921875', 'game_y': '0.579999983', 'game_z': '2613.489990234', 'angle_rad': '-2.922728378', 'sx': '1.280000053', 'sy': '1.037707448', 'sz': '0.993103438', 'threshold_x': '4681.523915482', 'threshold_z': '2608.526597595', 'outward_x': '0.217121132', 'outward_z': '-0.976144669', 'shell_width': '21.299200875', 'shell_depth': '10.169379209', 'ground_storey_height': '4.182998723', 'upper_storey_height': '3.227270163', 'storeys': '2', 'door_width': '2.892800119', 'door_height': '2.845393822', 'door_local_x': '0.000000000', 'door_local_z': '5.084689604', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=195
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
