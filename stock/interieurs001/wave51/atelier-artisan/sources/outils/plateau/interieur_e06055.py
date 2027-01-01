"""E06055 — Maison-atelier de petites terrines à double prise ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E06055', 'entrance_id': '106055', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+09', 'plan_x': '1940.500000000', 'plan_z': '2703.970000000', 'game_x': '4774.500000000', 'game_y': '0.736119986', 'game_z': '2485.969970703', 'angle_rad': '-2.821673797', 'sx': '0.986111111', 'sy': '0.990780532', 'sz': '0.843103432', 'threshold_x': '4775.857553711', 'threshold_z': '2481.872305908', 'outward_x': '0.314489536', 'outward_z': '-0.949260940', 'shell_width': '16.408888892', 'shell_depth': '8.633379141', 'ground_storey_height': '3.702546849', 'upper_storey_height': '3.081327456', 'storeys': '3', 'door_width': '2.228611112', 'door_height': '2.716720220', 'door_local_x': '0.000000000', 'door_local_z': '4.316689571', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=129
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
