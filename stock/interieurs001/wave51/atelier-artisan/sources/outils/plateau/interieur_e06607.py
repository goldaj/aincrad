"""E06607 — Maison-atelier de petits rouleaux de bordure à deux épingles ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E06607', 'entrance_id': '106607', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+10', 'plan_x': '-2280.920000000', 'plan_z': '2795.390000000', 'game_x': '553.080017090', 'game_y': '0.620440006', 'game_z': '2577.389892578', 'angle_rad': '0.355523578', 'sx': '1.053888893', 'sy': '0.960093021', 'sz': '1.190517264', 'threshold_x': '550.958305969', 'threshold_z': '2583.104158325', 'outward_x': '-0.348081249', 'outward_z': '0.937464370', 'shell_width': '17.536711174', 'shell_depth': '12.190896785', 'ground_storey_height': '3.587867621', 'upper_storey_height': '2.985889297', 'storeys': '3', 'door_width': '2.381788897', 'door_height': '2.632575065', 'door_local_x': '0.000000000', 'door_local_z': '6.095448393', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=132
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
