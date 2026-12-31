"""E06926 — Housses pour cartes en cuir ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E06926', 'entrance_id': '106926', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+10', 'plan_x': '-1488.380000000', 'plan_z': '2848.890000000', 'game_x': '1345.619995117', 'game_y': '0.560000002', 'game_z': '2630.889892578', 'angle_rad': '-2.748195462', 'sx': '1.268333367', 'sy': '1.024542093', 'sz': '0.964655186', 'threshold_x': '1347.513266907', 'threshold_z': '2626.328140259', 'outward_x': '0.383328308', 'outward_z': '-0.923612152', 'shell_width': '21.105067234', 'shell_depth': '9.878069101', 'ground_storey_height': '3.922971675', 'upper_storey_height': '3.186325910', 'storeys': '2', 'door_width': '2.866433410', 'door_height': '2.809294420', 'door_local_x': '0.000000000', 'door_local_z': '4.939034551', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=182
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
