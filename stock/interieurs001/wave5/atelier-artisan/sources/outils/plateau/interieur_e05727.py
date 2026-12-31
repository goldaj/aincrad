"""E05727 — Trousse de toilette des voyageurs ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E05727', 'entrance_id': '105727', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+04_+09', 'plan_x': '-1721.030000000', 'plan_z': '2650.200000000', 'game_x': '1112.969970703', 'game_y': '0.810000002', 'game_z': '2432.199951172', 'angle_rad': '-2.494599104', 'sx': '0.846666672', 'sy': '1.132546186', 'sz': '0.868103434', 'threshold_x': '1115.649186401', 'threshold_z': '2428.653534851', 'outward_x': '0.602790287', 'outward_z': '-0.797899661', 'shell_width': '14.088533414', 'shell_depth': '8.889379164', 'ground_storey_height': '4.066973356', 'upper_storey_height': '3.522218640', 'storeys': '3', 'door_width': '1.913466678', 'door_height': '3.105441643', 'door_local_x': '0.000000000', 'door_local_z': '4.444689582', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=26
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
