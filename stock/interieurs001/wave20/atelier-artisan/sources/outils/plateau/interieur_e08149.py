"""E08149 — Atelier des pains de table aux trois épis ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E08149', 'entrance_id': '108149', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+11', 'plan_x': '2352.300000000', 'plan_z': '3069.700000000', 'game_x': '5186.299804688', 'game_y': '0.289999992', 'game_z': '2851.699951172', 'angle_rad': '-2.472084396', 'sx': '0.912777784', 'sy': '0.949985683', 'sz': '1.028448291', 'threshold_x': '5189.567673035', 'threshold_z': '2847.571009216', 'outward_x': '0.620600474', 'outward_z': '-0.784126936', 'shell_width': '15.188622326', 'shell_depth': '10.531310499', 'ground_storey_height': '3.411398588', 'upper_storey_height': '2.954455474', 'storeys': '3', 'door_width': '2.062877792', 'door_height': '2.604860743', 'door_local_x': '0.000000000', 'door_local_z': '5.265655250', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=199
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
