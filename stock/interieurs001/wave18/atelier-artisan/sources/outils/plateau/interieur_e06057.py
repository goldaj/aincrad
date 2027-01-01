"""E06057 — Atelier des étuis de voyage en tissu gaufré ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E06057', 'entrance_id': '106057', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+09', 'plan_x': '2365.190000000', 'plan_z': '2704.120000000', 'game_x': '5199.189941406', 'game_y': '0.735520005', 'game_z': '2486.120117188', 'angle_rad': '-2.865830636', 'sx': '1.222777756', 'sy': '1.059484720', 'sz': '1.237068979', 'threshold_x': '5200.914508209', 'threshold_z': '2480.025627441', 'outward_x': '0.272280243', 'outward_z': '-0.962217995', 'shell_width': '20.347021855', 'shell_depth': '12.667586340', 'ground_storey_height': '4.056766994', 'upper_storey_height': '3.294997480', 'storeys': '2', 'door_width': '2.763477728', 'door_height': '2.905107103', 'door_local_x': '0.000000000', 'door_local_z': '6.333793170', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=142
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
