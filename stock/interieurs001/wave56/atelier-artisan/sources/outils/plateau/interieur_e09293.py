"""E09293 — Maison-atelier de maquettes de kiosques à auvent cylindrique ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E09293', 'entrance_id': '109293', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+20_+11', 'plan_x': '2420.450000000', 'plan_z': '3250.180000000', 'game_x': '5254.450195312', 'game_y': '0.059999999', 'game_z': '3032.179931641', 'angle_rad': '0.602138619', 'sx': '1.122777776', 'sy': '1.080117941', 'sz': '0.899137921', 'threshold_x': '5251.842695312', 'threshold_z': '3035.973867493', 'outward_x': '-0.566406259', 'outward_z': '0.824126173', 'shell_width': '18.683022194', 'shell_depth': '9.207172313', 'ground_storey_height': '4.135771596', 'upper_storey_height': '3.359166796', 'storeys': '2', 'door_width': '2.537477774', 'door_height': '2.961683394', 'door_local_x': '0.000000000', 'door_local_z': '4.603586156', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=353
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
