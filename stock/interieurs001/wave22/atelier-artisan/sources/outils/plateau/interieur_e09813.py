"""E09813 — Maison-atelier des assembleurs de supports de gobelets ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E09813', 'entrance_id': '109813', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+05_+12', 'plan_x': '-1390.270000000', 'plan_z': '3324.610000000', 'game_x': '1443.729980469', 'game_y': '-0.029999999', 'game_z': '3106.610107422', 'angle_rad': '-0.327947363', 'sx': '1.076666696', 'sy': '1.084450603', 'sz': '1.198275843', 'threshold_x': '1445.706122437', 'threshold_z': '3112.418308716', 'outward_x': '0.322100465', 'outward_z': '0.946705493', 'shell_width': '17.915733818', 'shell_depth': '12.270344632', 'ground_storey_height': '4.052591902', 'upper_storey_height': '3.372641374', 'storeys': '3', 'door_width': '2.433266732', 'door_height': '2.973563552', 'door_local_x': '0.000000000', 'door_local_z': '6.135172316', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=313
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
