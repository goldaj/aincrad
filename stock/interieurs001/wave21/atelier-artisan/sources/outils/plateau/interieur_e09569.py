"""E09569 — Maison-atelier de confection de petits mobiles textiles ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E09569', 'entrance_id': '109569', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+05_+11', 'plan_x': '-1522.220000000', 'plan_z': '3287.480000000', 'game_x': '1311.780029297', 'game_y': '0.010000000', 'game_z': '3069.479980469', 'angle_rad': '-0.320966054', 'sx': '1.427222235', 'sy': '0.989818275', 'sz': '1.231034465', 'threshold_x': '1313.768488617', 'threshold_z': '3075.460994873', 'outward_x': '0.315483426', 'outward_z': '0.948931087', 'shell_width': '23.748977985', 'shell_depth': '12.605792918', 'ground_storey_height': '3.989957466', 'upper_storey_height': '3.078334835', 'storeys': '2', 'door_width': '3.225522250', 'door_height': '2.714081710', 'door_local_x': '0.000000000', 'door_local_z': '6.302896459', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=349
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
