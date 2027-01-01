"""E09691 — Maison-atelier de montage des boîtes à peigne en corne factice ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E09691', 'entrance_id': '109691', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+12', 'plan_x': '681.480000000', 'plan_z': '3306.180000000', 'game_x': '3515.479980469', 'game_y': '-0.010000000', 'game_z': '3088.179931641', 'angle_rad': '0.298800366', 'sx': '1.418888942', 'sy': '1.069226980', 'sz': '1.131896502', 'threshold_x': '3513.773992157', 'threshold_z': '3093.718453369', 'outward_x': '-0.294373941', 'outward_z': '0.955690318', 'shell_width': '23.610312003', 'shell_depth': '11.590620183', 'ground_storey_height': '3.995701225', 'upper_storey_height': '3.325295908', 'storeys': '3', 'door_width': '3.206689010', 'door_height': '2.931820380', 'door_local_x': '0.000000000', 'door_local_z': '5.795310092', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=385
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
