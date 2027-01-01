"""E09304 — Maison-atelier de sculpture des petits animaux à tête de renard ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E09304', 'entrance_id': '109304', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+17_+11', 'plan_x': '1741.370000000', 'plan_z': '3251.710000000', 'game_x': '4575.370117188', 'game_y': '0.059999999', 'game_z': '3033.709960938', 'angle_rad': '-2.672099102', 'sx': '0.935555564', 'sy': '1.029879332', 'sz': '1.088793134', 'threshold_x': '4577.892269135', 'threshold_z': '3028.738527832', 'outward_x': '0.452434694', 'outward_z': '-0.891797537', 'shell_width': '15.567644585', 'shell_depth': '11.149241690', 'ground_storey_height': '3.848659062', 'upper_storey_height': '3.202924721', 'storeys': '3', 'door_width': '2.114355575', 'door_height': '2.823929127', 'door_local_x': '0.000000000', 'door_local_z': '5.574620845', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=342
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
