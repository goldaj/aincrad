"""E06147 — Maison-atelier de pots à épaule saillante et goulot évasé ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E06147', 'entrance_id': '106147', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+09', 'plan_x': '1919.790000000', 'plan_z': '2719.410000000', 'game_x': '4753.790039062', 'game_y': '0.719999969', 'game_z': '2501.409912109', 'angle_rad': '0.269129767', 'sx': '1.003333357', 'sy': '1.051166892', 'sz': '0.912931045', 'threshold_x': '4752.547201843', 'threshold_z': '2505.915859985', 'outward_x': '-0.265892631', 'outward_z': '0.964002650', 'shell_width': '16.695467062', 'shell_depth': '9.348413901', 'ground_storey_height': '3.928210676', 'upper_storey_height': '3.269129034', 'storeys': '3', 'door_width': '2.267533387', 'door_height': '2.882299618', 'door_local_x': '0.000000000', 'door_local_z': '4.674206950', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=102
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
