"""E08600 — Atelier des étiquettes à plantes sculptées ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E08600', 'entrance_id': '108600', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+11', 'plan_x': '-2279.440000000', 'plan_z': '3146.820000000', 'game_x': '554.559997559', 'game_y': '0.189999998', 'game_z': '2928.820068359', 'angle_rad': '-2.820277532', 'sx': '0.712777761', 'sy': '1.065748453', 'sz': '1.103448259', 'threshold_x': '556.344241333', 'threshold_z': '2923.459557495', 'outward_x': '0.315814649', 'outward_z': '-0.948820904', 'shell_width': '11.860621943', 'shell_depth': '11.299310169', 'ground_storey_height': '4.080750827', 'upper_storey_height': '3.314477689', 'storeys': '2', 'door_width': '1.610877740', 'door_height': '2.922282259', 'door_local_x': '0.000000000', 'door_local_z': '5.649655084', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=251
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
