"""E05040 — Maison-atelier de montage de petits bancs à deux supports en X ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E05040', 'entrance_id': '105040', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+09', 'plan_x': '529.480000000', 'plan_z': '2541.010000000', 'game_x': '3363.479980469', 'game_y': '0.939999998', 'game_z': '2323.010009766', 'angle_rad': '0.716632205', 'sx': '1.040555564', 'sy': '0.972493351', 'sz': '1.232758600', 'threshold_x': '3359.334130859', 'threshold_z': '2327.769189453', 'outward_x': '-0.656849010', 'outward_z': '0.754022134', 'shell_width': '17.314844589', 'shell_depth': '12.623448068', 'ground_storey_height': '3.634207651', 'upper_storey_height': '3.024454320', 'storeys': '3', 'door_width': '2.351655575', 'door_height': '2.666576767', 'door_local_x': '0.000000000', 'door_local_z': '6.311724034', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=93
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
