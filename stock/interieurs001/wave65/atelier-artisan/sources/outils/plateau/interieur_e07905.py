"""E07905 — Maison-atelier de treillis à nervures courtes en V ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E07905', 'entrance_id': '107905', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+10', 'plan_x': '-679.030000000', 'plan_z': '3024.490000000', 'game_x': '2154.969970703', 'game_y': '0.340000004', 'game_z': '2806.489990234', 'angle_rad': '-2.789559760', 'sx': '1.166666713', 'sy': '1.083991051', 'sz': '0.868103467', 'threshold_x': '2156.502529755', 'threshold_z': '2802.317876892', 'outward_x': '0.344806743', 'outward_z': '-0.938673697', 'shell_width': '19.413334103', 'shell_depth': '8.889379503', 'ground_storey_height': '4.050874557', 'upper_storey_height': '3.371212168', 'storeys': '3', 'door_width': '2.636666771', 'door_height': '2.972303461', 'door_local_x': '0.000000000', 'door_local_z': '4.444689752', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=235
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
