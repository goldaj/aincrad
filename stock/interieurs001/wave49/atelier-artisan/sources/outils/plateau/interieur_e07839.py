"""E07839 — Maison-atelier de montage des petits supports de vases à deux arcades ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E07839', 'entrance_id': '107839', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+10', 'plan_x': '2489.660000000', 'plan_z': '3012.270000000', 'game_x': '5323.660156250', 'game_y': '0.359999985', 'game_z': '2794.270019531', 'angle_rad': '-2.541548494', 'sx': '0.984444455', 'sy': '1.080955505', 'sz': '0.825000020', 'threshold_x': '5326.045360107', 'threshold_z': '2790.783907166', 'outward_x': '0.564678919', 'outward_z': '-0.825310680', 'shell_width': '16.381155726', 'shell_depth': '8.448000205', 'ground_storey_height': '4.138978630', 'upper_storey_height': '3.361771622', 'storeys': '2', 'door_width': '2.224844468', 'door_height': '2.963979996', 'door_local_x': '0.000000000', 'door_local_z': '4.224000103', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=244
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
