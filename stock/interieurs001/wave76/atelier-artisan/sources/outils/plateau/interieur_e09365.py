"""E09365 — Maison-atelier de porte-linges en H avec barre haute et tablette basse ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E09365', 'entrance_id': '109365', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+15_+11', 'plan_x': '1042.880000000', 'plan_z': '3260.520000000', 'game_x': '3876.879882812', 'game_y': '0.049999997', 'game_z': '3042.520019531', 'angle_rad': '-0.565312180', 'sx': '0.962222213', 'sy': '1.020178556', 'sz': '0.873275874', 'threshold_x': '3879.274997864', 'threshold_z': '3046.295573425', 'outward_x': '0.535679454', 'outward_z': '0.844421413', 'shell_width': '16.011377619', 'shell_depth': '8.942344953', 'ground_storey_height': '3.663461196', 'upper_storey_height': '3.172755311', 'storeys': '3', 'door_width': '2.174622201', 'door_height': '2.797329602', 'door_local_x': '0.000000000', 'door_local_z': '4.471172477', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=350
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
