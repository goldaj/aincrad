"""E06334 — Cadrans orientables de voyage ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E06334', 'entrance_id': '106334', 'model': 'Rue0', 'bank': 'ville', 'role_hint': 'Cadran', 'roof': 'ardoise', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+12_+09', 'plan_x': '313.070000000', 'plan_z': '2749.150000000', 'game_x': '3147.070068359', 'game_y': '0.680000007', 'game_z': '2531.149902344', 'angle_rad': '2.717477662', 'sx': '1.249444490', 'sy': '0.993445396', 'sz': '1.244827607', 'threshold_x': '3144.447274475', 'threshold_z': '2525.341057739', 'outward_x': '-0.411514343', 'outward_z': '-0.911403284', 'shell_width': '20.790756320', 'shell_depth': '12.747034698', 'ground_storey_height': '3.953912678', 'upper_storey_height': '3.089615183', 'storeys': '2', 'door_width': '2.321467863', 'door_height': '2.651505763', 'door_local_x': '0.000000000', 'door_local_z': '6.373517349', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=106
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
