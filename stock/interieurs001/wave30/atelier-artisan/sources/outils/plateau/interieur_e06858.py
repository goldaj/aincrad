"""E06858 — Maison-atelier de décoration de pots à moulure double ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E06858', 'entrance_id': '106858', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+17_+10', 'plan_x': '1557.640000000', 'plan_z': '2836.830000000', 'game_x': '4391.640136719', 'game_y': '0.569999993', 'game_z': '2618.830078125', 'angle_rad': '-0.265464586', 'sx': '1.110555569', 'sy': '1.036007285', 'sz': '0.895689680', 'threshold_x': '4392.843290558', 'threshold_z': '2623.255367432', 'outward_x': '0.262357608', 'outward_z': '0.964970717', 'shell_width': '18.479644674', 'shell_depth': '9.171862321', 'ground_storey_height': '3.871559224', 'upper_storey_height': '3.221982657', 'storeys': '3', 'door_width': '2.509855587', 'door_height': '2.840731976', 'door_local_x': '0.000000000', 'door_local_z': '4.585931160', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=156
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
