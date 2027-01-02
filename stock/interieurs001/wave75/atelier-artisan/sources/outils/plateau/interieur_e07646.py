"""E07646 — Maison-atelier de treillis à nervures en deux bandes en N ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E07646', 'entrance_id': '107646', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+10', 'plan_x': '980.700000000', 'plan_z': '2974.690000000', 'game_x': '3814.699951172', 'game_y': '0.403239995', 'game_z': '2756.689941406', 'angle_rad': '2.966361590', 'sx': '0.767777780', 'sy': '0.982657492', 'sz': '1.247413841', 'threshold_x': '3813.586511383', 'threshold_z': '2750.400987549', 'outward_x': '-0.174335667', 'outward_z': '-0.984686283', 'shell_width': '12.775822257', 'shell_depth': '12.773517728', 'ground_storey_height': '3.528723054', 'upper_storey_height': '3.056064801', 'storeys': '3', 'door_width': '1.735177782', 'door_height': '2.694446844', 'door_local_x': '0.000000000', 'door_local_z': '6.386758864', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=267
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
