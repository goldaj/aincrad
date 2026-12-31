"""E06241 — Capuchons des chemins ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E06241', 'entrance_id': '106241', 'model': 'Rue2', 'bank': 'ville', 'role_hint': 'Drap', 'roof': 'pots', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+09_+09', 'plan_x': '-304.500000000', 'plan_z': '2734.750000000', 'game_x': '2529.500000000', 'game_y': '0.699999988', 'game_z': '2516.750000000', 'angle_rad': '0.675791504', 'sx': '0.909999994', 'sy': '1.056329608', 'sz': '1.149137932', 'threshold_x': '2525.819728394', 'threshold_z': '2521.340445251', 'outward_x': '-0.625515053', 'outward_z': '0.780212098', 'shell_width': '15.142399907', 'shell_depth': '11.767172422', 'ground_storey_height': '4.037291762', 'upper_storey_height': '3.285185081', 'storeys': '2', 'door_width': '1.690779990', 'door_height': '2.819343724', 'door_local_x': '0.000000000', 'door_local_z': '5.883586211', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=121
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
