"""E07840 — Atelier des feuilles reliées par ficelles ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E07840', 'entrance_id': '107840', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+10', 'plan_x': '-289.050000000', 'plan_z': '3012.440000000', 'game_x': '2544.949951172', 'game_y': '0.359999985', 'game_z': '2794.439941406', 'angle_rad': '-2.813819815', 'sx': '1.415000002', 'sy': '0.965364218', 'sz': '1.213793076', 'threshold_x': '2546.950656586', 'threshold_z': '2788.556176758', 'outward_x': '0.321935238', 'outward_z': '-0.946761693', 'shell_width': '23.545600036', 'shell_depth': '12.429241102', 'ground_storey_height': '3.891383162', 'upper_storey_height': '3.002282717', 'storeys': '2', 'door_width': '3.197900005', 'door_height': '2.647028685', 'door_local_x': '0.000000000', 'door_local_z': '6.214620551', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=223
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
