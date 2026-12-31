"""E06011 — Atelier des pots à oreilles de préhension ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E06011', 'entrance_id': '106011', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+09', 'plan_x': '-2238.970000000', 'plan_z': '2696.410000000', 'game_x': '595.030029297', 'game_y': '0.746360004', 'game_z': '2478.409912109', 'angle_rad': '-2.822022853', 'sx': '0.946666661', 'sy': '1.010089278', 'sz': '1.104310306', 'threshold_x': '596.806301117', 'threshold_z': '2473.042105103', 'outward_x': '0.314158171', 'outward_z': '-0.949370656', 'shell_width': '15.752533246', 'shell_depth': '11.308137537', 'ground_storey_height': '4.071669881', 'upper_storey_height': '3.141377655', 'storeys': '2', 'door_width': '2.139466655', 'door_height': '2.769664801', 'door_local_x': '0.000000000', 'door_local_z': '5.654068769', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=160
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
