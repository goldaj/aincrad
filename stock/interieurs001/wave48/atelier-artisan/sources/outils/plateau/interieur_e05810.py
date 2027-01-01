"""E05810 — Maison-atelier de montage des petits repose-mains de calligraphe ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E05810', 'entrance_id': '105810', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+09', 'plan_x': '673.760000000', 'plan_z': '2663.370000000', 'game_x': '3507.760009766', 'game_y': '0.788519979', 'game_z': '2445.370117188', 'angle_rad': '-2.419724461', 'sx': '1.268333310', 'sy': '1.092237592', 'sz': '1.175000026', 'threshold_x': '3511.735310669', 'threshold_z': '2440.854672546', 'outward_x': '0.660788038', 'outward_z': '-0.750572561', 'shell_width': '21.105066278', 'shell_depth': '12.032000262', 'ground_storey_height': '4.081691880', 'upper_storey_height': '3.396858910', 'storeys': '3', 'door_width': '2.866433281', 'door_height': '2.994915477', 'door_local_x': '0.000000000', 'door_local_z': '6.016000131', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=109
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
