"""E06539 — Atelier des coupes de service bicolores ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E06539', 'entrance_id': '106539', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+10', 'plan_x': '-1984.750000000', 'plan_z': '2784.320000000', 'game_x': '849.250000000', 'game_y': '0.634719968', 'game_z': '2566.320068359', 'angle_rad': '2.944195922', 'sx': '1.362222209', 'sy': '1.116249323', 'sz': '1.086206844', 'threshold_x': '848.159317322', 'threshold_z': '2560.866688843', 'outward_x': '-0.196117284', 'outward_z': '-0.980580446', 'shell_width': '22.667377558', 'shell_depth': '11.122758085', 'ground_storey_height': '4.008451319', 'upper_storey_height': '3.471535394', 'storeys': '3', 'door_width': '3.078622192', 'door_height': '3.060755643', 'door_local_x': '0.000000000', 'door_local_z': '5.561379043', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=117
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
