"""E06613 — Atelier des petits carnets de comptes à spirale de fil ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E06613', 'entrance_id': '106613', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+10', 'plan_x': '-579.740000000', 'plan_z': '2795.960000000', 'game_x': '2254.260009766', 'game_y': '0.620000005', 'game_z': '2577.959960938', 'angle_rad': '0.383797913', 'sx': '1.178888882', 'sy': '1.035136580', 'sz': '1.057758637', 'threshold_x': '2252.232120209', 'threshold_z': '2582.981687012', 'outward_x': '-0.374444774', 'outward_z': '0.927249218', 'shell_width': '19.616710999', 'shell_depth': '10.831448439', 'ground_storey_height': '4.172635556', 'upper_storey_height': '3.219274765', 'storeys': '2', 'door_width': '2.664288874', 'door_height': '2.838344504', 'door_local_x': '0.000000000', 'door_local_z': '5.415724219', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=160
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
