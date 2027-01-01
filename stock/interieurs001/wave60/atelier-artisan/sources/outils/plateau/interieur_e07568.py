"""E07568 — Maison-atelier de présentoirs à tablettes à bandeau haut ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E07568', 'entrance_id': '107568', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+10', 'plan_x': '-1765.440000000', 'plan_z': '2960.600000000', 'game_x': '1068.560058594', 'game_y': '0.419999987', 'game_z': '2742.600097656', 'angle_rad': '0.675093359', 'sx': '0.696111110', 'sy': '1.109216571', 'sz': '1.249137917', 'threshold_x': '1064.563007813', 'threshold_z': '2747.592803040', 'outward_x': '-0.624970200', 'outward_z': '0.780648608', 'shell_width': '11.583288868', 'shell_depth': '12.791172267', 'ground_storey_height': '4.145142325', 'upper_storey_height': '3.449663535', 'storeys': '3', 'door_width': '1.573211108', 'door_height': '3.041471837', 'door_local_x': '0.000000000', 'door_local_z': '6.395586134', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=156
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
