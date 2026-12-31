"""E07116 — Atelier des jardinières à bords rainurés ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E07116', 'entrance_id': '107116', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+10', 'plan_x': '-1608.650000000', 'plan_z': '2883.140000000', 'game_x': '1225.349975586', 'game_y': '0.519439995', 'game_z': '2665.139892578', 'angle_rad': '-2.853787856', 'sx': '0.923888903', 'sy': '0.934218943', 'sz': '0.916379311', 'threshold_x': '1226.681751251', 'threshold_z': '2660.641010132', 'outward_x': '0.283847998', 'outward_z': '-0.958869289', 'shell_width': '15.373511346', 'shell_depth': '9.383724141', 'ground_storey_height': '3.577124333', 'upper_storey_height': '2.905420913', 'storeys': '2', 'door_width': '2.087988921', 'door_height': '2.561628342', 'door_local_x': '0.000000000', 'door_local_z': '4.691862070', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=211
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
