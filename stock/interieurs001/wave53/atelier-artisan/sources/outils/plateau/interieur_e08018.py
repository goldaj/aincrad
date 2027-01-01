"""E08018 — Maison-atelier de pains ovales à deux tresses ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E08018', 'entrance_id': '108018', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+20_+11', 'plan_x': '2350.680000000', 'plan_z': '3046.370000000', 'game_x': '5184.680175781', 'game_y': '0.310000002', 'game_z': '2828.370117188', 'angle_rad': '-2.490235781', 'sx': '0.898888894', 'sy': '1.109549642', 'sz': '1.121551717', 'threshold_x': '5188.161564331', 'threshold_z': '2823.803449097', 'outward_x': '0.606266033', 'outward_z': '-0.795261905', 'shell_width': '14.957511202', 'shell_depth': '11.484689580', 'ground_storey_height': '4.146387011', 'upper_storey_height': '3.450699385', 'storeys': '3', 'door_width': '2.031488901', 'door_height': '3.042385117', 'door_local_x': '0.000000000', 'door_local_z': '5.742344790', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=262
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
