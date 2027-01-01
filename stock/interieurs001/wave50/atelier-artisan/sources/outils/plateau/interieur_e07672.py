"""E07672 — Maison-atelier de montage des petits supports de vases à quatre demi-arcs ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E07672', 'entrance_id': '107672', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+10', 'plan_x': '1104.590000000', 'plan_z': '2979.500000000', 'game_x': '3938.590087891', 'game_y': '0.399999976', 'game_z': '2761.500000000', 'angle_rad': '-0.099658304', 'sx': '1.098333275', 'sy': '1.004898071', 'sz': '0.893965543', 'threshold_x': '3939.045479546', 'threshold_z': '2766.054393005', 'outward_x': '0.099493421', 'outward_z': '0.995038220', 'shell_width': '18.276265697', 'shell_depth': '9.154207165', 'ground_storey_height': '3.847754715', 'upper_storey_height': '3.125233002', 'storeys': '2', 'door_width': '2.482233202', 'door_height': '2.755430511', 'door_local_x': '0.000000000', 'door_local_z': '4.577103583', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=174
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
