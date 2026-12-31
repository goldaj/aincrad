"""E07660 — Atelier des miches à croûte quadrillée ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E07660', 'entrance_id': '107660', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+10', 'plan_x': '-2440.880000000', 'plan_z': '2977.670000000', 'game_x': '393.119995117', 'game_y': '0.399999976', 'game_z': '2759.669921875', 'angle_rad': '0.293738904', 'sx': '1.005000006', 'sy': '1.051521182', 'sz': '1.227586207', 'threshold_x': '391.300210266', 'threshold_z': '2765.685953979', 'outward_x': '-0.289533000', 'outward_z': '0.957168032', 'shell_width': '16.723200105', 'shell_depth': '12.570482757', 'ground_storey_height': '3.929534657', 'upper_storey_height': '3.270230876', 'storeys': '3', 'door_width': '2.271300014', 'door_height': '2.883271081', 'door_local_x': '0.000000000', 'door_local_z': '6.285241379', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=303
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
