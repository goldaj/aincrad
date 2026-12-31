"""E06953 — Atelier des pots à cactus fictifs ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E06953', 'entrance_id': '106953', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+10', 'plan_x': '732.380000000', 'plan_z': '2853.640000000', 'game_x': '3566.379882812', 'game_y': '0.557439983', 'game_z': '2635.639892578', 'angle_rad': '-0.496895270', 'sx': '0.773333316', 'sy': '0.989218354', 'sz': '1.103448287', 'threshold_x': '3569.073065186', 'threshold_z': '2640.606317139', 'outward_x': '0.476698575', 'outward_z': '0.879066817', 'shell_width': '12.868266379', 'shell_depth': '11.299310459', 'ground_storey_height': '3.696708990', 'upper_storey_height': '3.076469082', 'storeys': '3', 'door_width': '1.747733294', 'door_height': '2.712436727', 'door_local_x': '0.000000000', 'door_local_z': '5.649655229', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=231
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
