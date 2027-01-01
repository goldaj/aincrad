"""E06741 — Maison-atelier de couture des petits coussins à lisières nouées ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E06741', 'entrance_id': '106741', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+19_+10', 'plan_x': '2084.010000000', 'plan_z': '2816.800000000', 'game_x': '4918.009765625', 'game_y': '0.599999964', 'game_z': '2598.800048828', 'angle_rad': '0.305781693', 'sx': '1.122222169', 'sy': '1.000049114', 'sz': '0.844827578', 'threshold_x': '4916.707617645', 'threshold_z': '2602.924913635', 'outward_x': '-0.301038699', 'outward_z': '0.953611924', 'shell_width': '18.673776897', 'shell_depth': '8.651034398', 'ground_storey_height': '3.829188058', 'upper_storey_height': '3.110152745', 'storeys': '2', 'door_width': '2.536222103', 'door_height': '2.742134671', 'door_local_x': '0.000000000', 'door_local_z': '4.325517199', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=147
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
