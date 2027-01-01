"""E07561 — Maison-atelier de montage des petits écritoires ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E07561', 'entrance_id': '107561', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+10', 'plan_x': '-1005.450000000', 'plan_z': '2959.610000000', 'game_x': '1828.550048828', 'game_y': '0.419999987', 'game_z': '2741.610107422', 'angle_rad': '-0.382576146', 'sx': '0.725555567', 'sy': '1.078002453', 'sz': '1.010344818', 'threshold_x': '1830.481177063', 'threshold_z': '2746.409098511', 'outward_x': '0.373311611', 'outward_z': '0.927706010', 'shell_width': '12.073244627', 'shell_depth': '10.345930935', 'ground_storey_height': '3.871106808', 'upper_storey_height': '3.352587628', 'storeys': '3', 'door_width': '1.639755580', 'door_height': '2.955882726', 'door_local_x': '0.000000000', 'door_local_z': '5.172965468', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=235
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
