"""E06385 — Maison-atelier de pots à deux cols et trois filets de glaçure ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E06385', 'entrance_id': '106385', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+09', 'plan_x': '565.520000000', 'plan_z': '2758.470000000', 'game_x': '3399.520019531', 'game_y': '0.669999957', 'game_z': '2540.469970703', 'angle_rad': '0.650309694', 'sx': '1.154999992', 'sy': '1.038600922', 'sz': '0.962068982', 'threshold_x': '3396.537782288', 'threshold_z': '2544.390391541', 'outward_x': '-0.605432919', 'outward_z': '0.795896338', 'shell_width': '19.219199863', 'shell_depth': '9.851586374', 'ground_storey_height': '3.881251644', 'upper_storey_height': '3.230048866', 'storeys': '3', 'door_width': '2.610299981', 'door_height': '2.847843727', 'door_local_x': '0.000000000', 'door_local_z': '4.925793187', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=146
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
