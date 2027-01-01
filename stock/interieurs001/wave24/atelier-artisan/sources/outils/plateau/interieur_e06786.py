"""E06786 — Maison-atelier des petits rouleaux de tissu à deux liens ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E06786', 'entrance_id': '106786', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+10', 'plan_x': '-1781.760000000', 'plan_z': '2825.230000000', 'game_x': '1052.239990234', 'game_y': '0.589999974', 'game_z': '2607.229980469', 'angle_rad': '0.635299865', 'sx': '1.396111066', 'sy': '1.052216291', 'sz': '0.951724135', 'threshold_x': '1049.348362427', 'threshold_z': '2611.152089233', 'outward_x': '-0.593418901', 'outward_z': '0.804893787', 'shell_width': '23.231288135', 'shell_depth': '9.745655143', 'ground_storey_height': '3.932132281', 'upper_storey_height': '3.272392666', 'storeys': '3', 'door_width': '3.155211009', 'door_height': '2.885177071', 'door_local_x': '0.000000000', 'door_local_z': '4.872827571', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=203
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
