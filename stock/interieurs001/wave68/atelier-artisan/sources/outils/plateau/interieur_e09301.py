"""E09301 — Maison-atelier de petits étuis à fermoir double et bride ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E09301', 'entrance_id': '109301', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+11', 'plan_x': '-1473.490000000', 'plan_z': '3251.400000000', 'game_x': '1360.510009766', 'game_y': '0.059999999', 'game_z': '3033.399902344', 'angle_rad': '2.846806538', 'sx': '0.822222212', 'sy': '1.061551809', 'sz': '1.168965500', 'threshold_x': '1358.771126556', 'threshold_z': '3027.672970581', 'outward_x': '-0.290535199', 'outward_z': '-0.956864305', 'shell_width': '13.681777599', 'shell_depth': '11.970206720', 'ground_storey_height': '3.967019111', 'upper_storey_height': '3.301426127', 'storeys': '3', 'door_width': '1.858222198', 'door_height': '2.910775061', 'door_local_x': '0.000000000', 'door_local_z': '5.985103360', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=317
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
