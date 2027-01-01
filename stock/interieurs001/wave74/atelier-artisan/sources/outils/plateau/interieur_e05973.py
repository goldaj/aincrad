"""E05973 — Maison-atelier de compotiers à pied double et bande de glaçure ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E05973', 'entrance_id': '105973', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+09', 'plan_x': '-1021.250000000', 'plan_z': '2691.130000000', 'game_x': '1812.750000000', 'game_y': '0.757479966', 'game_z': '2473.129882812', 'angle_rad': '-3.033905837', 'sx': '0.869444441', 'sy': '1.052553892', 'sz': '1.201724081', 'threshold_x': '1813.411298523', 'threshold_z': '2467.012696533', 'outward_x': '0.107478806', 'outward_z': '-0.994207376', 'shell_width': '14.467555493', 'shell_depth': '12.305654588', 'ground_storey_height': '3.779721027', 'upper_storey_height': '3.273442605', 'storeys': '3', 'door_width': '1.964944436', 'door_height': '2.886102772', 'door_local_x': '0.000000000', 'door_local_z': '6.152827294', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=144
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
