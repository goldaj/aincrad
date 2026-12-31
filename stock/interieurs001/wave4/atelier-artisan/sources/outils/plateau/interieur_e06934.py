"""E06934 — Tissus à carreaux des chambres ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E06934', 'entrance_id': '106934', 'model': 'Rue2', 'bank': 'ville', 'role_hint': 'Drap', 'roof': 'pots', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+10', 'plan_x': '-837.520000000', 'plan_z': '2850.320000000', 'game_x': '1996.479980469', 'game_y': '0.560000002', 'game_z': '2632.320068359', 'angle_rad': '0.407534374', 'sx': '0.895000010', 'sy': '0.996127963', 'sz': '0.872413770', 'threshold_x': '1994.709594727', 'threshold_z': '2636.421003113', 'outward_x': '-0.396346842', 'outward_z': '0.918100856', 'shell_width': '14.892800166', 'shell_depth': '8.933517007', 'ground_storey_height': '3.807201075', 'upper_storey_height': '3.097957965', 'storeys': '2', 'door_width': '1.662910019', 'door_height': '2.658665533', 'door_local_x': '0.000000000', 'door_local_z': '4.466758503', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=201
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
