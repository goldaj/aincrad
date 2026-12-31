"""E06903 — Atelier des cloches de protection végétale ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E06903', 'entrance_id': '106903', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+10', 'plan_x': '-1083.390000000', 'plan_z': '2846.180000000', 'game_x': '1750.609985352', 'game_y': '0.560000002', 'game_z': '2628.179931641', 'angle_rad': '2.774549912', 'sx': '1.098888917', 'sy': '0.965628624', 'sz': '1.206896527', 'threshold_x': '1748.392498322', 'threshold_z': '2622.412208862', 'outward_x': '-0.358856721', 'outward_z': '-0.933392658', 'shell_width': '18.285511585', 'shell_depth': '12.358620437', 'ground_storey_height': '3.608554168', 'upper_storey_height': '3.003105021', 'storeys': '3', 'door_width': '2.483488953', 'door_height': '2.647753687', 'door_local_x': '0.000000000', 'door_local_z': '6.179310218', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=181
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
