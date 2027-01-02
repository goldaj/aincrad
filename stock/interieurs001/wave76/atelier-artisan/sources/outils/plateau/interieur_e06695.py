"""E06695 — Maison-atelier de bols à anse courte et ressaut intérieur ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E06695', 'entrance_id': '106695', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+10', 'plan_x': '-1649.920000000', 'plan_z': '2809.920000000', 'game_x': '1184.079956055', 'game_y': '0.610000014', 'game_z': '2591.919921875', 'angle_rad': '0.373674990', 'sx': '0.821111125', 'sy': '1.012551188', 'sz': '0.962931051', 'threshold_x': '1182.280236816', 'threshold_z': '2596.509905701', 'outward_x': '-0.365039276', 'outward_z': '0.930992120', 'shell_width': '13.663289128', 'shell_depth': '9.860413958', 'ground_storey_height': '3.636071318', 'upper_storey_height': '3.149034196', 'storeys': '3', 'door_width': '1.855711144', 'door_height': '2.776415359', 'door_local_x': '0.000000000', 'door_local_z': '4.930206979', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=79
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
