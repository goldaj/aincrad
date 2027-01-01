"""E07059 — Atelier des porte-registres à deux compartiments ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E07059', 'entrance_id': '107059', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+10', 'plan_x': '2372.200000000', 'plan_z': '2872.390000000', 'game_x': '5206.200195312', 'game_y': '0.529999971', 'game_z': '2654.389892578', 'angle_rad': '0.233001438', 'sx': '1.271111165', 'sy': '1.041883945', 'sz': '0.981034460', 'threshold_x': '5205.040413971', 'threshold_z': '2659.277059021', 'outward_x': '-0.230898891', 'outward_z': '0.972977750', 'shell_width': '21.151289784', 'shell_depth': '10.045792871', 'ground_storey_height': '4.199834184', 'upper_storey_height': '3.240259070', 'storeys': '2', 'door_width': '2.872711233', 'door_height': '2.856845778', 'door_local_x': '0.000000000', 'door_local_z': '5.022896435', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=229
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
