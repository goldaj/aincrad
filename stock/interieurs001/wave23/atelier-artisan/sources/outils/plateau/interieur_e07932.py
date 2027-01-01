"""E07932 — Maison-atelier des assembleurs de supports de notes ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E07932', 'entrance_id': '107932', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+10', 'plan_x': '1016.540000000', 'plan_z': '3029.850000000', 'game_x': '3850.540039062', 'game_y': '0.329999983', 'game_z': '2811.850097656', 'angle_rad': '-0.172787604', 'sx': '1.420555530', 'sy': '1.052410722', 'sz': '0.906896565', 'threshold_x': '3851.338359222', 'threshold_z': '2816.424266052', 'outward_x': '0.171929108', 'outward_z': '0.985109325', 'shell_width': '23.638044022', 'shell_depth': '9.286620826', 'ground_storey_height': '4.029680654', 'upper_storey_height': '3.272997345', 'storeys': '2', 'door_width': '3.210455498', 'door_height': '2.885710199', 'door_local_x': '0.000000000', 'door_local_z': '4.643310413', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=229
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
