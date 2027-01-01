"""E08280 — Maison-atelier de petits étuis à bride croisée et passant ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E08280', 'entrance_id': '108280', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+11', 'plan_x': '-1779.050000000', 'plan_z': '3093.220000000', 'game_x': '1054.949951172', 'game_y': '0.259119987', 'game_z': '2875.219970703', 'angle_rad': '-2.509085298', 'sx': '0.777777765', 'sy': '1.073488712', 'sz': '1.150000009', 'threshold_x': '1058.430753479', 'threshold_z': '2870.471017151', 'outward_x': '0.591168916', 'outward_z': '-0.806547775', 'shell_width': '12.942222003', 'shell_depth': '11.776000092', 'ground_storey_height': '4.011627318', 'upper_storey_height': '3.338549895', 'storeys': '3', 'door_width': '1.757777748', 'door_height': '2.943506049', 'door_local_x': '0.000000000', 'door_local_z': '5.888000046', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=266
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
