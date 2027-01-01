"""E06632 — Maison-atelier de tressage des rubans à boucle latérale ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E06632', 'entrance_id': '106632', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+10', 'plan_x': '-2146.270000000', 'plan_z': '2799.270000000', 'game_x': '687.729980469', 'game_y': '0.620000005', 'game_z': '2581.270019531', 'angle_rad': '-0.227765476', 'sx': '1.084444425', 'sy': '1.075046778', 'sz': '0.906896535', 'threshold_x': '688.778445816', 'threshold_z': '2585.793408813', 'outward_x': '0.225801275', 'outward_z': '0.974173385', 'shell_width': '18.045155231', 'shell_depth': '9.286620523', 'ground_storey_height': '4.116354112', 'upper_storey_height': '3.343395479', 'storeys': '2', 'door_width': '2.450844400', 'door_height': '2.947778265', 'door_local_x': '0.000000000', 'door_local_z': '4.643310261', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=146
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
