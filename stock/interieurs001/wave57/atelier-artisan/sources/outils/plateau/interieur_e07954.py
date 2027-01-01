"""E07954 — Maison-atelier de pots à fougère à trois nervures ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E07954', 'entrance_id': '107954', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+10', 'plan_x': '1108.300000000', 'plan_z': '3033.340000000', 'game_x': '3942.300048828', 'game_y': '0.328639984', 'game_z': '2815.340087891', 'angle_rad': '-0.176976386', 'sx': '0.774999972', 'sy': '1.075998187', 'sz': '1.215517291', 'threshold_x': '3943.395711746', 'threshold_z': '2821.466329346', 'outward_x': '0.176053996', 'outward_z': '0.984380511', 'shell_width': '12.895999539', 'shell_depth': '12.446897058', 'ground_storey_height': '4.119997058', 'upper_storey_height': '3.346354362', 'storeys': '2', 'door_width': '1.751499937', 'door_height': '2.950387029', 'door_local_x': '0.000000000', 'door_local_z': '6.223448529', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=176
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
