"""E05876 — Maison-atelier de glaçage de vases à base en gradin ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E05876', 'entrance_id': '105876', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+09', 'plan_x': '-912.870000000', 'plan_z': '2675.780000000', 'game_x': '1921.130004883', 'game_y': '0.769999981', 'game_z': '2457.780029297', 'angle_rad': '-0.671079090', 'sx': '1.289444484', 'sy': '1.072126269', 'sz': '1.200862057', 'threshold_x': '1924.953281860', 'threshold_z': '2462.595166321', 'outward_x': '0.621831439', 'outward_z': '0.783151110', 'shell_width': '21.456356209', 'shell_depth': '12.296827462', 'ground_storey_height': '4.006535869', 'upper_storey_height': '3.334312698', 'storeys': '3', 'door_width': '2.914144533', 'door_height': '2.939770231', 'door_local_x': '0.000000000', 'door_local_z': '6.148413731', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=122
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
