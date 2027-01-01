"""E09275 — Maison-atelier de boîtes à accessoires avec poignée transverse ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E09275', 'entrance_id': '109275', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+11', 'plan_x': '1495.800000000', 'plan_z': '3247.320000000', 'game_x': '4329.799804688', 'game_y': '0.059999999', 'game_z': '3029.320068359', 'angle_rad': '2.836334567', 'sx': '0.991666671', 'sy': '1.085341692', 'sz': '0.956896571', 'threshold_x': '4328.327369232', 'threshold_z': '3024.647255859', 'outward_x': '-0.300539340', 'outward_z': '-0.953769419', 'shell_width': '16.501333405', 'shell_depth': '9.798620889', 'ground_storey_height': '4.155773339', 'upper_storey_height': '3.375412662', 'storeys': '2', 'door_width': '2.241166676', 'door_height': '2.976006919', 'door_local_x': '0.000000000', 'door_local_z': '4.899310444', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=346
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
