"""E08276 — Maison-atelier de petits étuis à fermoir et deux brides en V ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E08276', 'entrance_id': '108276', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+11', 'plan_x': '-1595.300000000', 'plan_z': '3092.860000000', 'game_x': '1238.699951172', 'game_y': '0.259999990', 'game_z': '2874.860107422', 'angle_rad': '-2.985734752', 'sx': '1.257777767', 'sy': '1.123009920', 'sz': '1.128448287', 'threshold_x': '1239.596803055', 'threshold_z': '2869.152484741', 'outward_x': '0.155227659', 'outward_z': '-0.987878724', 'shell_width': '20.929422039', 'shell_depth': '11.555310461', 'ground_storey_height': '4.196688071', 'upper_storey_height': '3.492560852', 'storeys': '3', 'door_width': '2.842577753', 'door_height': '3.079293201', 'door_local_x': '0.000000000', 'door_local_z': '5.777655231', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=262
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
