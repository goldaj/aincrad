"""E07677 — Atelier des pochettes à broder ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E07677', 'entrance_id': '107677', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+01_+10', 'plan_x': '-2524.340000000', 'plan_z': '2980.480000000', 'game_x': '309.660003662', 'game_y': '0.399999976', 'game_z': '2762.479980469', 'angle_rad': '-0.715061400', 'sx': '0.930000006', 'sy': '1.065331221', 'sz': '1.224137932', 'threshold_x': '313.769432983', 'threshold_z': '2767.212340088', 'outward_x': '0.655663778', 'outward_z': '0.755052985', 'shell_width': '15.475200099', 'shell_depth': '12.535172422', 'ground_storey_height': '3.825604413', 'upper_storey_height': '3.313180096', 'storeys': '3', 'door_width': '2.101800013', 'door_height': '2.921138207', 'door_local_x': '0.000000000', 'door_local_z': '6.267586211', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=135
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
