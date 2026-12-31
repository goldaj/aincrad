"""E06784 — Écharpes de laine des campagnes ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E06784', 'entrance_id': '106784', 'model': 'Rue2', 'bank': 'ville', 'role_hint': 'Drap', 'roof': 'pots', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+10', 'plan_x': '-1037.840000000', 'plan_z': '2824.740000000', 'game_x': '1796.160034180', 'game_y': '0.589999974', 'game_z': '2606.739990234', 'angle_rad': '-2.690250518', 'sx': '0.932222232', 'sy': '0.984583616', 'sz': '0.820689677', 'threshold_x': '1797.992805939', 'threshold_z': '2602.958829956', 'outward_x': '0.436173664', 'outward_z': '-0.899862509', 'shell_width': '15.512177945', 'shell_depth': '8.403862296', 'ground_storey_height': '3.763078581', 'upper_storey_height': '3.062055047', 'storeys': '2', 'door_width': '1.732068908', 'door_height': '2.627853672', 'door_local_x': '0.000000000', 'door_local_z': '4.201931148', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=212
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
