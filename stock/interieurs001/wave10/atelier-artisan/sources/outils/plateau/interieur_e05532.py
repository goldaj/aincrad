"""E05532 — Atelier des porte-livres sculptés ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E05532', 'entrance_id': '105532', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+12_+09', 'plan_x': '365.480000000', 'plan_z': '2618.290000000', 'game_x': '3199.479980469', 'game_y': '0.839999974', 'game_z': '2400.290039062', 'angle_rad': '-2.452536646', 'sx': '1.045555541', 'sy': '1.029651046', 'sz': '1.237068958', 'threshold_x': '3203.507062073', 'threshold_z': '2395.401322632', 'outward_x': '0.635808848', 'outward_z': '-0.771846558', 'shell_width': '17.398044203', 'shell_depth': '12.667586129', 'ground_storey_height': '3.847805958', 'upper_storey_height': '3.202214752', 'storeys': '3', 'door_width': '2.362955523', 'door_height': '2.823303168', 'door_local_x': '0.000000000', 'door_local_z': '6.333793065', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=25
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
