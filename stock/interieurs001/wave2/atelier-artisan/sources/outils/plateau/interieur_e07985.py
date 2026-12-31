"""E07985 — Veilleuses du foyer ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E07985', 'entrance_id': '107985', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+11', 'plan_x': '-2434.720000000', 'plan_z': '3040.940000000', 'game_x': '399.279998779', 'game_y': '0.319999993', 'game_z': '2822.939941406', 'angle_rad': '-2.816612354', 'sx': '0.747222233', 'sy': '0.987482786', 'sz': '0.843103456', 'threshold_x': '400.658275146', 'threshold_z': '2818.849200134', 'outward_x': '0.319290117', 'outward_z': '-0.947657017', 'shell_width': '12.433777956', 'shell_depth': '8.633379384', 'ground_storey_height': '3.980543111', 'upper_storey_height': '3.071071465', 'storeys': '2', 'door_width': '1.688722246', 'door_height': '2.707677800', 'door_local_x': '0.000000000', 'door_local_z': '4.316689692', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=240
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
