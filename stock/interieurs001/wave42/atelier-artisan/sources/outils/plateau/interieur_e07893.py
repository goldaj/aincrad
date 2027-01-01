"""E07893 — Maison-atelier de préparation des pots à feuilles en étages ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E07893', 'entrance_id': '107893', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+19_+10', 'plan_x': '2241.570000000', 'plan_z': '3022.930000000', 'game_x': '5075.569824219', 'game_y': '0.340279996', 'game_z': '2804.929931641', 'angle_rad': '2.680825719', 'sx': '0.848888898', 'sy': '1.091055274', 'sz': '1.127586210', 'threshold_x': '5073.002838135', 'threshold_z': '2799.758771362', 'outward_x': '-0.444635190', 'outward_z': '-0.895711755', 'shell_width': '14.125511258', 'shell_depth': '11.546482786', 'ground_storey_height': '4.077273559', 'upper_storey_height': '3.393181902', 'storeys': '3', 'door_width': '1.918488909', 'door_height': '2.991673561', 'door_local_x': '0.000000000', 'door_local_z': '5.773241393', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=212
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
