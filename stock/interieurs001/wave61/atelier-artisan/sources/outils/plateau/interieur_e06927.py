"""E06927 — Maison-atelier de petits métiers à tisser à trois bandes ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E06927', 'entrance_id': '106927', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+10', 'plan_x': '1904.510000000', 'plan_z': '2848.890000000', 'game_x': '4738.509765625', 'game_y': '0.560000002', 'game_z': '2630.889892578', 'angle_rad': '-2.833018439', 'sx': '1.000555529', 'sy': '1.026324749', 'sz': '0.876724157', 'threshold_x': '4739.873024750', 'threshold_z': '2626.613083191', 'outward_x': '0.303700503', 'outward_z': '-0.952767550', 'shell_width': '16.649244005', 'shell_depth': '8.977655368', 'ground_storey_height': '3.835375587', 'upper_storey_height': '3.191869969', 'storeys': '3', 'door_width': '2.261255496', 'door_height': '2.814182462', 'door_local_x': '0.000000000', 'door_local_z': '4.488827684', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=150
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
