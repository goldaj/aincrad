"""E08258 — Maison-atelier de jardinières à trois tringles transversales et pieds carrés ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E08258', 'entrance_id': '108258', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+11', 'plan_x': '-831.290000000', 'plan_z': '3089.530000000', 'game_x': '2002.709960938', 'game_y': '0.259999990', 'game_z': '2871.530029297', 'angle_rad': '-2.837905362', 'sx': '0.701666681', 'sy': '1.056853533', 'sz': '1.249137885', 'threshold_x': '2004.622502136', 'threshold_z': '2865.427103271', 'outward_x': '0.299040793', 'outward_z': '-0.954240328', 'shell_width': '11.675733578', 'shell_depth': '12.791171941', 'ground_storey_height': '3.795161036', 'upper_storey_height': '3.286814487', 'storeys': '3', 'door_width': '1.585766700', 'door_height': '2.897892387', 'door_local_x': '0.000000000', 'door_local_z': '6.395585971', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=178
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
