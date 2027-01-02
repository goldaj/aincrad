"""E08964 — Maison-atelier de étuis à boucle ronde et passant double ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E08964', 'entrance_id': '108964', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+11', 'plan_x': '2499.430000000', 'plan_z': '3202.700000000', 'game_x': '5333.430175781', 'game_y': '0.119999997', 'game_z': '2984.699951172', 'angle_rad': '0.612086993', 'sx': '1.303888873', 'sy': '1.016755700', 'sz': '1.009482783', 'threshold_x': '5330.460445862', 'threshold_z': '2988.930155945', 'outward_x': '-0.574576811', 'outward_z': '0.818450663', 'shell_width': '21.696710841', 'shell_depth': '10.337103698', 'ground_storey_height': '3.651169719', 'upper_storey_height': '3.162110227', 'storeys': '3', 'door_width': '2.946788852', 'door_height': '2.787944130', 'door_local_x': '0.000000000', 'door_local_z': '5.168551849', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=271
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
