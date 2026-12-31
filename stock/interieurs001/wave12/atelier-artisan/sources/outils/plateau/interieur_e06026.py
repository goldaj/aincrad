"""E06026 — Atelier des plats carrés à angles doux ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E06026', 'entrance_id': '106026', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+12_+09', 'plan_x': '327.410000000', 'plan_z': '2699.410000000', 'game_x': '3161.409912109', 'game_y': '0.740000010', 'game_z': '2481.409912109', 'angle_rad': '-2.481683645', 'sx': '1.074444452', 'sy': '0.999045193', 'sz': '1.248275852', 'threshold_x': '3165.327987976', 'threshold_z': '2476.360578918', 'outward_x': '0.613044967', 'outward_z': '-0.790048016', 'shell_width': '17.878755673', 'shell_depth': '12.782344725', 'ground_storey_height': '3.587571289', 'upper_storey_height': '3.107030551', 'storeys': '3', 'door_width': '2.428244460', 'door_height': '2.739381920', 'door_local_x': '0.000000000', 'door_local_z': '6.391172363', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=89
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
