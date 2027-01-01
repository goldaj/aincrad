"""E05508 — Maison-atelier de montage des petits repose-plats à deux arches ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E05508', 'entrance_id': '105508', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+09', 'plan_x': '-1207.610000000', 'plan_z': '2614.790000000', 'game_x': '1626.390014648', 'game_y': '0.849999964', 'game_z': '2396.790039062', 'angle_rad': '0.045378562', 'sx': '1.397222244', 'sy': '1.023324490', 'sz': '0.937931060', 'threshold_x': '1626.172172203', 'threshold_z': '2401.587302551', 'outward_x': '-0.045362990', 'outward_z': '0.998970570', 'shell_width': '23.249778142', 'shell_depth': '9.604414050', 'ground_storey_height': '3.918309471', 'upper_storey_height': '3.182539163', 'storeys': '2', 'door_width': '3.157722272', 'door_height': '2.805955750', 'door_local_x': '0.000000000', 'door_local_z': '4.802207025', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=98
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
