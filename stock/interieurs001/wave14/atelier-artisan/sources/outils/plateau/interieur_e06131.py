"""E06131 — Atelier des terrines à double oreille ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E06131', 'entrance_id': '106131', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+03_+09', 'plan_x': '-2000.020000000', 'plan_z': '2716.070000000', 'game_x': '833.979980469', 'game_y': '0.719999969', 'game_z': '2498.070068359', 'angle_rad': '-0.265115519', 'sx': '0.747222218', 'sy': '0.997193635', 'sz': '0.987068990', 'threshold_x': '835.304179077', 'threshold_z': '2502.947293396', 'outward_x': '0.262020752', 'outward_z': '0.965062239', 'shell_width': '12.433777707', 'shell_depth': '10.107586460', 'ground_storey_height': '4.019687541', 'upper_storey_height': '3.101272203', 'storeys': '2', 'door_width': '1.688722213', 'door_height': '2.734304946', 'door_local_x': '0.000000000', 'door_local_z': '5.053793230', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=108
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
