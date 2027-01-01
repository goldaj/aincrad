"""E07992 — Maison-atelier de fabrication des jardinières à deux traverses ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E07992', 'entrance_id': '107992', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+11', 'plan_x': '1232.530000000', 'plan_z': '3042.310000000', 'game_x': '4066.530029297', 'game_y': '0.319999993', 'game_z': '2824.310058594', 'angle_rad': '2.979102498', 'sx': '0.692222219', 'sy': '1.004301310', 'sz': '1.002586215', 'threshold_x': '4065.699593735', 'threshold_z': '2819.244434814', 'outward_x': '-0.161776060', 'outward_z': '-0.986827496', 'shell_width': '11.518577726', 'shell_depth': '10.266482844', 'ground_storey_height': '4.048338579', 'upper_storey_height': '3.123377073', 'storeys': '2', 'door_width': '1.564422215', 'door_height': '2.753794191', 'door_local_x': '0.000000000', 'door_local_z': '5.133241422', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=225
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
