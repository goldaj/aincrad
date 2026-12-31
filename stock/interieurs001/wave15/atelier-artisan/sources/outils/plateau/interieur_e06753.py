"""E06753 — Atelier des carnets à poches de feuillets ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E06753', 'entrance_id': '106753', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+01_+10', 'plan_x': '-2414.140000000', 'plan_z': '2819.460000000', 'game_x': '419.859985352', 'game_y': '0.599999964', 'game_z': '2601.459960938', 'angle_rad': '0.305781692', 'sx': '0.750555541', 'sy': '1.018047571', 'sz': '1.076724187', 'threshold_x': '418.200410919', 'threshold_z': '2606.717059326', 'outward_x': '-0.301038698', 'outward_z': '0.953611925', 'shell_width': '12.489244199', 'shell_depth': '11.025655675', 'ground_storey_height': '3.898104150', 'upper_storey_height': '3.166127946', 'storeys': '2', 'door_width': '1.696255522', 'door_height': '2.791486440', 'door_local_x': '0.000000000', 'door_local_z': '5.512827837', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=203
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
