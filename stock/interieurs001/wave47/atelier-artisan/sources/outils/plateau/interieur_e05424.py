"""E05424 — Maison-atelier de montage de dessous-de-plat à trois traverses ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E05424', 'entrance_id': '105424', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+09', 'plan_x': '883.640000000', 'plan_z': '2601.640000000', 'game_x': '3717.639892578', 'game_y': '0.870000005', 'game_z': '2383.639892578', 'angle_rad': '-0.511032385', 'sx': '1.118888871', 'sy': '0.961318254', 'sz': '1.165517277', 'threshold_x': '3720.558440247', 'threshold_z': '2388.844940186', 'outward_x': '0.489077995', 'outward_z': '0.872240056', 'shell_width': '18.618310811', 'shell_depth': '11.934896914', 'ground_storey_height': '3.680887596', 'upper_storey_height': '2.989699771', 'storeys': '2', 'door_width': '2.528688848', 'door_height': '2.635934654', 'door_local_x': '0.000000000', 'door_local_z': '5.967448457', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=133
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
