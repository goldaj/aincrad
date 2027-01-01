"""E06246 — Maison-atelier de tournage des petits pots à lait ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E06246', 'entrance_id': '106246', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+09', 'plan_x': '-827.280000000', 'plan_z': '2735.300000000', 'game_x': '2006.719970703', 'game_y': '0.699999988', 'game_z': '2517.300048828', 'angle_rad': '-2.703340490', 'sx': '0.932222243', 'sy': '1.045311332', 'sz': '1.256034532', 'threshold_x': '2009.448969727', 'threshold_z': '2511.476905518', 'outward_x': '0.424357458', 'outward_z': '-0.905494753', 'shell_width': '15.512178129', 'shell_depth': '12.861793605', 'ground_storey_height': '3.753712992', 'upper_storey_height': '3.250918242', 'storeys': '3', 'door_width': '2.106822270', 'door_height': '2.866243672', 'door_local_x': '0.000000000', 'door_local_z': '6.430896803', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=104
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
