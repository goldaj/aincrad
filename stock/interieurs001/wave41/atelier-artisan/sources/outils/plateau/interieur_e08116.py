"""E08116 — Maison-atelier de fabrication des petites jardinières à côtés inclinés ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E08116', 'entrance_id': '108116', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+11', 'plan_x': '-2139.940000000', 'plan_z': '3063.680000000', 'game_x': '694.059997559', 'game_y': '0.297279984', 'game_z': '2845.679931641', 'angle_rad': '-0.024434610', 'sx': '1.395000005', 'sy': '1.055248976', 'sz': '0.987068976', 'threshold_x': '694.183472729', 'threshold_z': '2850.732216187', 'outward_x': '0.024432179', 'outward_z': '0.999701490', 'shell_width': '23.212800077', 'shell_depth': '10.107586309', 'ground_storey_height': '4.040548328', 'upper_storey_height': '3.281824315', 'storeys': '2', 'door_width': '3.152700011', 'door_height': '2.893492692', 'door_local_x': '0.000000000', 'door_local_z': '5.053793155', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=252
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
