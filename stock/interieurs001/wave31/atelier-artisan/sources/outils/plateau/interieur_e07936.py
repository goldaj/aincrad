"""E07936 — Maison-atelier de présentation des petits bols d’amandes ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E07936', 'entrance_id': '107936', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+20_+10', 'plan_x': '2396.130000000', 'plan_z': '3030.520000000', 'game_x': '5230.129882812', 'game_y': '0.329999983', 'game_z': '2812.520019531', 'angle_rad': '0.615752138', 'sx': '0.932777755', 'sy': '1.037803173', 'sz': '0.965517267', 'threshold_x': '5227.274682007', 'threshold_z': '2816.555550537', 'outward_x': '-0.577572685', 'outward_z': '0.816339263', 'shell_width': '15.521421847', 'shell_depth': '9.886896811', 'ground_storey_height': '4.183384591', 'upper_storey_height': '3.227567868', 'storeys': '2', 'door_width': '2.108077727', 'door_height': '2.845656301', 'door_local_x': '0.000000000', 'door_local_z': '4.943448406', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=299
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
