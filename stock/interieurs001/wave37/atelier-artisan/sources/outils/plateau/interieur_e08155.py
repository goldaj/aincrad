"""E08155 — Maison-atelier de préparation des petits pains tressés courts ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E08155', 'entrance_id': '108155', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+19_+11', 'plan_x': '2235.260000000', 'plan_z': '3070.610000000', 'game_x': '5069.259765625', 'game_y': '0.289559990', 'game_z': '2852.610107422', 'angle_rad': '2.717303087', 'sx': '1.401666627', 'sy': '1.154841781', 'sz': '0.864655192', 'threshold_x': '5067.437273254', 'threshold_z': '2848.575611572', 'outward_x': '-0.411673446', 'outward_z': '-0.911331429', 'shell_width': '23.323732674', 'shell_depth': '8.854069167', 'ground_storey_height': '4.147036834', 'upper_storey_height': '3.591557938', 'storeys': '3', 'door_width': '3.167766577', 'door_height': '3.166576163', 'door_local_x': '0.000000000', 'door_local_z': '4.427034583', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=205
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
