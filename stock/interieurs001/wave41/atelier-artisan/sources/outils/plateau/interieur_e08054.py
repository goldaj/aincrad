"""E08054 — Maison-atelier de préparation des pots à trois feuilles rondes ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E08054', 'entrance_id': '108054', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+13_+11', 'plan_x': '679.410000000', 'plan_z': '3052.950000000', 'game_x': '3513.409912109', 'game_y': '0.310000002', 'game_z': '2834.949951172', 'angle_rad': '2.917666917', 'sx': '0.803888881', 'sy': '1.046060801', 'sz': '0.978448251', 'threshold_x': '3512.297472839', 'threshold_z': '2830.065371094', 'outward_x': '-0.222059048', 'outward_z': '-0.975033219', 'shell_width': '13.376710987', 'shell_depth': '10.019310090', 'ground_storey_height': '3.756404335', 'upper_storey_height': '3.253249090', 'storeys': '3', 'door_width': '1.816788872', 'door_height': '2.868298715', 'door_local_x': '0.000000000', 'door_local_z': '5.009655045', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=179
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
