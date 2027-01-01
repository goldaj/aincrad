"""E07605 — Maison-atelier de fabrication des petits treillages à branche centrale ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E07605', 'entrance_id': '107605', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+10', 'plan_x': '-1878.410000000', 'plan_z': '2968.190000000', 'game_x': '955.590026855', 'game_y': '0.409999996', 'game_z': '2750.189941406', 'angle_rad': '0.696735410', 'sx': '1.160555558', 'sy': '0.953781426', 'sz': '0.940517229', 'threshold_x': '952.499869995', 'threshold_z': '2753.883106995', 'outward_x': '-0.641717363', 'outward_z': '0.766941214', 'shell_width': '19.311644484', 'shell_depth': '9.630896424', 'ground_storey_height': '3.564281189', 'upper_storey_height': '2.966260235', 'storeys': '3', 'door_width': '2.622855561', 'door_height': '2.615268670', 'door_local_x': '0.000000000', 'door_local_z': '4.815448212', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=226
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
