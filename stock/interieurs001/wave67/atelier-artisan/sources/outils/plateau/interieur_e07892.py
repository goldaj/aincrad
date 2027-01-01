"""E07892 — Maison-atelier de jardinières à casiers en grille diagonale ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E07892', 'entrance_id': '107892', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+01_+10', 'plan_x': '-2360.840000000', 'plan_z': '3022.890000000', 'game_x': '473.160003662', 'game_y': '0.340440005', 'game_z': '2804.889892578', 'angle_rad': '-2.863910767', 'sx': '1.211111128', 'sy': '1.040508509', 'sz': '1.154310369', 'threshold_x': '474.780113525', 'threshold_z': '2799.206217651', 'outward_x': '0.274127073', 'outward_z': '-0.961693479', 'shell_width': '20.152889167', 'shell_depth': '11.820138179', 'ground_storey_height': '3.736466055', 'upper_storey_height': '3.235981462', 'storeys': '3', 'door_width': '2.737111149', 'door_height': '2.853074331', 'door_local_x': '0.000000000', 'door_local_z': '5.910069089', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=200
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
