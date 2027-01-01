"""E05444 — Maison-atelier de remise en état des petites coupes ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E05444', 'entrance_id': '105444', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+10_+09', 'plan_x': '-38.540000000', 'plan_z': '2605.020000000', 'game_x': '2795.459960938', 'game_y': '0.861919940', 'game_z': '2387.020019531', 'angle_rad': '-0.459545219', 'sx': '0.698333310', 'sy': '1.064172864', 'sz': '1.235344785', 'threshold_x': '2798.265339355', 'threshold_z': '2392.688796997', 'outward_x': '0.443540553', 'outward_z': '0.896254304', 'shell_width': '11.620266280', 'shell_depth': '12.649930597', 'ground_storey_height': '4.074717896', 'upper_storey_height': '3.309577607', 'storeys': '2', 'door_width': '1.578233281', 'door_height': '2.917961993', 'door_local_x': '0.000000000', 'door_local_z': '6.324965298', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=45
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
