"""E09276 — Maison-atelier de finition des étuis à fermeture à bouton décoratif ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E09276', 'entrance_id': '109276', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+11', 'plan_x': '1241.080000000', 'plan_z': '3247.380000000', 'game_x': '4075.080078125', 'game_y': '0.059999999', 'game_z': '3029.379882812', 'angle_rad': '-2.768441269', 'sx': '1.016666656', 'sy': '1.092994332', 'sz': '1.254310316', 'threshold_x': '4077.421254730', 'threshold_z': '3023.399760742', 'outward_x': '0.364551753', 'outward_z': '-0.931183129', 'shell_width': '16.917333161', 'shell_depth': '12.844137631', 'ground_storey_height': '4.084519820', 'upper_storey_height': '3.399212373', 'storeys': '3', 'door_width': '2.297666643', 'door_height': '2.996990459', 'door_local_x': '0.000000000', 'door_local_z': '6.422068816', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=303
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
