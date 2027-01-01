"""E07037 — Maison-atelier de cahiers à dos à deux reliefs ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E07037', 'entrance_id': '107037', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+10', 'plan_x': '-678.940000000', 'plan_z': '2868.410000000', 'game_x': '2155.060058594', 'game_y': '0.529999971', 'game_z': '2650.409912109', 'angle_rad': '0.406487190', 'sx': '1.069444427', 'sy': '1.152300358', 'sz': '1.057758607', 'threshold_x': '2152.918761444', 'threshold_z': '2655.384338074', 'outward_x': '-0.395385204', 'outward_z': '0.918515400', 'shell_width': '17.795555259', 'shell_depth': '10.831448132', 'ground_storey_height': '4.137910585', 'upper_storey_height': '3.583654113', 'storeys': '3', 'door_width': '2.416944404', 'door_height': '3.159607581', 'door_local_x': '0.000000000', 'door_local_z': '5.415724066', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=185
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
