"""E07138 — Tampons décoratifs en bois ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E07138', 'entrance_id': '107138', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+10', 'plan_x': '861.440000000', 'plan_z': '2887.760000000', 'game_x': '3695.439941406', 'game_y': '0.509999990', 'game_z': '2669.760009766', 'angle_rad': '2.673844414', 'sx': '1.386111142', 'sy': '1.009647608', 'sz': '1.074999999', 'threshold_x': '3692.958311462', 'threshold_z': '2664.847217407', 'outward_x': '-0.450877541', 'outward_z': '-0.892585818', 'shell_width': '23.064889407', 'shell_depth': '11.007999988', 'ground_storey_height': '3.773053110', 'upper_storey_height': '3.140004060', 'storeys': '3', 'door_width': '3.132611181', 'door_height': '2.768453741', 'door_local_x': '0.000000000', 'door_local_z': '5.503999994', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=167
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
