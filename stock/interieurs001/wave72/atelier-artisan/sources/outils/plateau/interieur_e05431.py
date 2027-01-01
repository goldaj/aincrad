"""E05431 — Maison-atelier de poignées tournées à collerette asymétrique ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E05431', 'entrance_id': '105431', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+09', 'plan_x': '1444.000000000', 'plan_z': '2602.320000000', 'game_x': '4278.000000000', 'game_y': '0.870000005', 'game_z': '2384.320068359', 'angle_rad': '3.048043009', 'sx': '1.173333368', 'sy': '1.035781860', 'sz': '1.017241389', 'threshold_x': '4277.513477974', 'threshold_z': '2379.134566040', 'outward_x': '-0.093413254', 'outward_z': '-0.995627422', 'shell_width': '19.524267250', 'shell_depth': '10.416551826', 'ground_storey_height': '3.719492661', 'upper_storey_height': '3.221281586', 'storeys': '3', 'door_width': '2.651733413', 'door_height': '2.840113861', 'door_local_x': '0.000000000', 'door_local_z': '5.208275913', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=118
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
