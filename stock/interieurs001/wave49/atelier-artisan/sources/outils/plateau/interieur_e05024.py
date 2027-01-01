"""E05024 — Maison-atelier de montage de petits cadres de tissage à deux bobines ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E05024', 'entrance_id': '105024', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+17_+09', 'plan_x': '1680.000000000', 'plan_z': '2539.200000000', 'game_x': '4514.000000000', 'game_y': '0.939999998', 'game_z': '2321.199951172', 'angle_rad': '-0.553094859', 'sx': '0.700555554', 'sy': '1.023862362', 'sz': '0.831896537', 'threshold_x': '4516.237514343', 'threshold_z': '2324.824210205', 'outward_x': '0.525323165', 'outward_z': '0.850902798', 'shell_width': '11.657244421', 'shell_depth': '8.518620540', 'ground_storey_height': '3.676689742', 'upper_storey_height': '3.184211946', 'storeys': '3', 'door_width': '1.583255552', 'door_height': '2.807430596', 'door_local_x': '0.000000000', 'door_local_z': '4.259310270', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=77
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
