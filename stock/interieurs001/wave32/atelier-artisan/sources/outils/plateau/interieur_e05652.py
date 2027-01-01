"""E05652 — Maison-atelier de montage de petites soupières à anses ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E05652', 'entrance_id': '105652', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+09', 'plan_x': '2252.550000000', 'plan_z': '2638.620000000', 'game_x': '5086.549804688', 'game_y': '0.819999993', 'game_z': '2420.620117188', 'angle_rad': '-2.892708692', 'sx': '0.749999973', 'sy': '1.070299745', 'sz': '1.139655121', 'threshold_x': '5087.987104645', 'threshold_z': '2414.964872437', 'outward_x': '0.246322462', 'outward_z': '-0.969187931', 'shell_width': '12.479999548', 'shell_depth': '11.670068442', 'ground_storey_height': '4.098177722', 'upper_storey_height': '3.328632206', 'storeys': '2', 'door_width': '1.694999939', 'door_height': '2.934761900', 'door_local_x': '0.000000000', 'door_local_z': '5.835034221', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=103
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
