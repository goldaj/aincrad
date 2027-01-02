"""E06896 — Maison-atelier de paquets à corde latérale et cachet carré double ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E06896', 'entrance_id': '106896', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+12_+10', 'plan_x': '399.780000000', 'plan_z': '2844.300000000', 'game_x': '3233.780029297', 'game_y': '0.564800024', 'game_z': '2626.300048828', 'angle_rad': '-2.437875917', 'sx': '1.129999995', 'sy': '1.087651014', 'sz': '1.110344860', 'threshold_x': '3237.458520203', 'threshold_z': '2621.965589294', 'outward_x': '0.647055948', 'outward_z': '-0.762442523', 'shell_width': '18.803199910', 'shell_depth': '11.369931362', 'ground_storey_height': '3.905754792', 'upper_storey_height': '3.382594655', 'storeys': '3', 'door_width': '2.553799988', 'door_height': '2.982339081', 'door_local_x': '0.000000000', 'door_local_z': '5.684965681', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=152
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
