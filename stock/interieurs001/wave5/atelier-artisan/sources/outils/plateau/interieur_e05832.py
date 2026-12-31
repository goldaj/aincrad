"""E05832 — Pots de boutures enracinées ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E05832', 'entrance_id': '105832', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+09', 'plan_x': '1502.450000000', 'plan_z': '2668.140000000', 'game_x': '4336.450195312', 'game_y': '0.779999971', 'game_z': '2450.139892578', 'angle_rad': '3.033905845', 'sx': '1.083888934', 'sy': '1.035658717', 'sz': '0.946551727', 'threshold_x': '4335.929315948', 'threshold_z': '2445.321620789', 'outward_x': '-0.107478798', 'outward_z': '-0.994207377', 'shell_width': '18.035911858', 'shell_depth': '9.692689689', 'ground_storey_height': '3.870256626', 'upper_storey_height': '3.220898610', 'storeys': '3', 'door_width': '2.449588990', 'door_height': '2.839776202', 'door_local_x': '0.000000000', 'door_local_z': '4.846344844', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=45
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
