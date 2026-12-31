"""E06937 — Pierres gravées des maisons ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E06937', 'entrance_id': '106937', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+10', 'plan_x': '2052.570000000', 'plan_z': '2850.990000000', 'game_x': '4886.569824219', 'game_y': '0.560000002', 'game_z': '2632.989990234', 'angle_rad': '0.209090438', 'sx': '0.888888905', 'sy': '0.991459072', 'sz': '0.850862083', 'threshold_x': '4885.665562363', 'threshold_z': '2637.251521912', 'outward_x': '-0.207570234', 'outward_z': '0.978220117', 'shell_width': '14.791111379', 'shell_depth': '8.712827725', 'ground_storey_height': '3.560329526', 'upper_storey_height': '3.083437713', 'storeys': '3', 'door_width': '2.008888925', 'door_height': '2.718580774', 'door_local_x': '0.000000000', 'door_local_z': '4.356413862', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=193
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
