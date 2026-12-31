"""E07425 — Atelier des biscuits à spirale de sucre ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E07425', 'entrance_id': '107425', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+19_+10', 'plan_x': '2030.800000000', 'plan_z': '2935.950000000', 'game_x': '4864.799804688', 'game_y': '0.449999988', 'game_z': '2717.949951172', 'angle_rad': '0.299498496', 'sx': '0.897777783', 'sy': '1.150665402', 'sz': '1.224999970', 'threshold_x': '4862.949307098', 'threshold_z': '2723.942750244', 'outward_x': '-0.295041065', 'outward_z': '0.955484573', 'shell_width': '14.939022305', 'shell_depth': '12.543999689', 'ground_storey_height': '4.132039460', 'upper_storey_height': '3.578569402', 'storeys': '3', 'door_width': '2.028977789', 'door_height': '3.155124533', 'door_local_x': '0.000000000', 'door_local_z': '6.271999844', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=251
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
