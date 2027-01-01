"""E05971 — Maison-atelier de terrines à double col et fond arrondi ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E05971', 'entrance_id': '105971', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+09', 'plan_x': '1021.730000000', 'plan_z': '2690.970000000', 'game_x': '3855.729980469', 'game_y': '0.758120000', 'game_z': '2472.969970703', 'angle_rad': '2.976659035', 'sx': '1.297777719', 'sy': '1.081672192', 'sz': '1.066379337', 'threshold_x': '3854.833542938', 'threshold_z': '2467.584202881', 'outward_x': '-0.164186851', 'outward_z': '-0.986429256', 'shell_width': '21.595021250', 'shell_depth': '10.919724407', 'ground_storey_height': '4.141722822', 'upper_storey_height': '3.364000516', 'storeys': '2', 'door_width': '2.932977646', 'door_height': '2.965945149', 'door_local_x': '0.000000000', 'door_local_z': '5.459862204', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=142
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
