"""E09298 — Maison-atelier de broches à trois perles et feuille oblique ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E09298', 'entrance_id': '109298', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+11', 'plan_x': '599.900000000', 'plan_z': '3251.020000000', 'game_x': '3433.899902344', 'game_y': '0.059999999', 'game_z': '3033.020019531', 'angle_rad': '-2.869670359', 'sx': '1.432222216', 'sy': '0.985382080', 'sz': '1.151724153', 'threshold_x': '3435.483693542', 'threshold_z': '3027.339862671', 'outward_x': '0.268583594', 'outward_z': '-0.963256380', 'shell_width': '23.832177679', 'shell_depth': '11.793655331', 'ground_storey_height': '3.538507050', 'upper_storey_height': '3.064538269', 'storeys': '3', 'door_width': '3.236822209', 'door_height': '2.701917664', 'door_local_x': '0.000000000', 'door_local_z': '5.896827666', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=347
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
