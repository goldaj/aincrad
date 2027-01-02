"""E07006 — Maison-atelier de pichets à nervures hautes et bec décentré ; invention non canonique, recette métier v77."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v77 import construire_candidat,run
ROW={'origin': 'E07006', 'entrance_id': '107006', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+10', 'plan_x': '1474.990000000', 'plan_z': '2864.340000000', 'game_x': '4308.990234375', 'game_y': '0.539999962', 'game_z': '2646.340087891', 'angle_rad': '-0.348716782', 'sx': '1.114999978', 'sy': '0.962621033', 'sz': '0.958620700', 'threshold_x': '4310.667306366', 'threshold_z': '2650.952814636', 'outward_x': '0.341692106', 'outward_z': '0.939811952', 'shell_width': '18.553599633', 'shell_depth': '9.816275973', 'ground_storey_height': '3.456772130', 'upper_storey_height': '2.993751413', 'storeys': '3', 'door_width': '2.519899950', 'door_height': '2.639506873', 'door_local_x': '0.000000000', 'door_local_z': '4.908137986', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=88
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
