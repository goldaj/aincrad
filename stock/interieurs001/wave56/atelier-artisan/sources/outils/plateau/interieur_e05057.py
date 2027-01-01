"""E05057 — Maison-atelier de boîtes à tiroir à deux poignées bombées ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E05057', 'entrance_id': '105057', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+09', 'plan_x': '-956.850000000', 'plan_z': '2543.400000000', 'game_x': '1877.150024414', 'game_y': '0.938399971', 'game_z': '2325.399902344', 'angle_rad': '-0.743335742', 'sx': '1.173888912', 'sy': '0.999924123', 'sz': '0.863793109', 'threshold_x': '1880.143021851', 'threshold_z': '2328.655903015', 'outward_x': '0.676747496', 'outward_z': '0.736215204', 'shell_width': '19.533511492', 'shell_depth': '8.845241439', 'ground_storey_height': '3.828709468', 'upper_storey_height': '3.109764023', 'storeys': '2', 'door_width': '2.652988941', 'door_height': '2.741791946', 'door_local_x': '0.000000000', 'door_local_z': '4.422620719', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=24
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
