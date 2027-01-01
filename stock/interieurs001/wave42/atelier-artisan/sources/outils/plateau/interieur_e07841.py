"""E07841 — Maison-atelier de montage des petits supports de jardinière à pieds évasés ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E07841', 'entrance_id': '107841', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+06_+10', 'plan_x': '-1225.700000000', 'plan_z': '3012.860000000', 'game_x': '1608.300048828', 'game_y': '0.359999985', 'game_z': '2794.860107422', 'angle_rad': '-0.068940508', 'sx': '1.024999969', 'sy': '0.999016345', 'sz': '1.025862111', 'threshold_x': '1608.661866112', 'threshold_z': '2800.100044556', 'outward_x': '0.068885911', 'outward_z': '0.997624544', 'shell_width': '17.055999476', 'shell_depth': '10.504828016', 'ground_storey_height': '3.825233583', 'upper_storey_height': '3.106940832', 'storeys': '2', 'door_width': '2.316499929', 'door_height': '2.739302817', 'door_local_x': '0.000000000', 'door_local_z': '5.252414008', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=246
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
