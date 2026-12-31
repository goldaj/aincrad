"""E07598 — Atelier des petits livres à soufflet ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E07598', 'entrance_id': '107598', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+10', 'plan_x': '-727.640000000', 'plan_z': '2966.650000000', 'game_x': '2106.360107422', 'game_y': '0.409999996', 'game_z': '2748.649902344', 'angle_rad': '-2.716081360', 'sx': '1.198888852', 'sy': '0.995367944', 'sz': '1.179310347', 'threshold_x': '2108.852540894', 'threshold_z': '2743.150261230', 'outward_x': '0.412786536', 'outward_z': '-0.910827797', 'shell_width': '19.949510497', 'shell_depth': '12.076137956', 'ground_storey_height': '4.012328183', 'upper_storey_height': '3.095594307', 'storeys': '2', 'door_width': '2.709488805', 'door_height': '2.729298903', 'door_local_x': '0.000000000', 'door_local_z': '6.038068978', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=164
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
