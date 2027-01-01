"""E09187 — Maison-atelier de sculpture des petits écureuils à queue dressée ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E09187', 'entrance_id': '109187', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+11', 'plan_x': '-1947.680000000', 'plan_z': '3234.310000000', 'game_x': '886.320007324', 'game_y': '0.079999998', 'game_z': '3016.310058594', 'angle_rad': '2.608045527', 'sx': '0.852222234', 'sy': '1.009236932', 'sz': '1.215517286', 'threshold_x': '883.154819641', 'threshold_z': '3010.951616821', 'outward_x': '-0.508590640', 'outward_z': '-0.861008456', 'shell_width': '14.180977967', 'shell_depth': '12.446897011', 'ground_storey_height': '3.864368212', 'upper_storey_height': '3.138726858', 'storeys': '2', 'door_width': '1.926022248', 'door_height': '2.767327667', 'door_local_x': '0.000000000', 'door_local_z': '6.223448505', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=322
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
