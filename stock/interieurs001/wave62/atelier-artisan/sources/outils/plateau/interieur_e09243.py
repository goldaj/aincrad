"""E09243 — Maison-atelier de broches à deux feuilles en V ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E09243', 'entrance_id': '109243', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+12_+11', 'plan_x': '467.460000000', 'plan_z': '3242.370000000', 'game_x': '3301.459960938', 'game_y': '0.070000000', 'game_z': '3024.370117188', 'angle_rad': '0.251851003', 'sx': '1.134444467', 'sy': '1.084231138', 'sz': '0.881034468', 'threshold_x': '3300.335859070', 'threshold_z': '3028.738707581', 'outward_x': '-0.249196994', 'outward_z': '0.968452817', 'shell_width': '18.877155926', 'shell_depth': '9.021792955', 'ground_storey_height': '3.893474017', 'upper_storey_height': '3.371958840', 'storeys': '3', 'door_width': '2.563844495', 'door_height': '2.972961781', 'door_local_x': '0.000000000', 'door_local_z': '4.510896478', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=292
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
