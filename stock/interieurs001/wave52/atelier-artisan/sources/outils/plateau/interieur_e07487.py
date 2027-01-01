"""E07487 — Maison-atelier de pots à trépied et feuilles courbes ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E07487', 'entrance_id': '107487', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+10', 'plan_x': '1284.060000000', 'plan_z': '2945.860000000', 'game_x': '4118.060058594', 'game_y': '0.438560009', 'game_z': '2727.860107422', 'angle_rad': '3.000395525', 'sx': '0.926666674', 'sy': '1.038724303', 'sz': '1.207758600', 'threshold_x': '4117.189832764', 'threshold_z': '2721.737922363', 'outward_x': '-0.140728430', 'outward_z': '-0.990048236', 'shell_width': '15.419733461', 'shell_depth': '12.367448061', 'ground_storey_height': '3.730058973', 'upper_storey_height': '3.230432583', 'storeys': '3', 'door_width': '2.094266684', 'door_height': '2.848182039', 'door_local_x': '0.000000000', 'door_local_z': '6.183724031', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=183
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
