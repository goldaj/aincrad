"""E08385 — Maison-atelier des petits pains à deux grignes ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E08385', 'entrance_id': '108385', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+11', 'plan_x': '1869.060000000', 'plan_z': '3112.260000000', 'game_x': '4703.060058594', 'game_y': '0.232959986', 'game_z': '2894.260009766', 'angle_rad': '-2.722015506', 'sx': '0.942777782', 'sy': '1.059266925', 'sz': '0.835344815', 'threshold_x': '4704.802384491', 'threshold_z': '2890.354022827', 'outward_x': '0.407374314', 'outward_z': '-0.913261281', 'shell_width': '15.687822292', 'shell_depth': '8.553930908', 'ground_storey_height': '3.803827527', 'upper_storey_height': '3.294320136', 'storeys': '3', 'door_width': '2.130677787', 'door_height': '2.904509908', 'door_local_x': '0.000000000', 'door_local_z': '4.276965454', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=252
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
