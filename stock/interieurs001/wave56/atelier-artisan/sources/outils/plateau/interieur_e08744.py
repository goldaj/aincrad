"""E08744 — Maison-atelier de petites gaines à bride ondulée ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E08744', 'entrance_id': '108744', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+08_+11', 'plan_x': '-619.360000000', 'plan_z': '3169.040000000', 'game_x': '2214.639892578', 'game_y': '0.159999996', 'game_z': '2951.040039062', 'angle_rad': '0.312762983', 'sx': '1.304444494', 'sy': '1.023347497', 'sz': '1.171551712', 'threshold_x': '2212.794269257', 'threshold_z': '2956.747386475', 'outward_x': '-0.307688750', 'outward_z': '0.951487064', 'shell_width': '21.705956378', 'shell_depth': '11.996689531', 'ground_storey_height': '3.918397566', 'upper_storey_height': '3.182610716', 'storeys': '2', 'door_width': '2.948044556', 'door_height': '2.806018837', 'door_local_x': '0.000000000', 'door_local_z': '5.998344766', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=245
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
