"""E06622 — Atelier des pichets nervurés ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E06622', 'entrance_id': '106622', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+10', 'plan_x': '-834.590000000', 'plan_z': '2797.600000000', 'game_x': '1999.410034180', 'game_y': '0.620000005', 'game_z': '2579.600097656', 'angle_rad': '0.460243337', 'sx': '0.864999986', 'sy': '1.003896236', 'sz': '0.992241376', 'threshold_x': '1997.153547668', 'threshold_z': '2584.151742554', 'outward_x': '-0.444166137', 'outward_z': '0.895944442', 'shell_width': '14.393599766', 'shell_depth': '10.160551687', 'ground_storey_height': '4.046705729', 'upper_storey_height': '3.122117295', 'storeys': '2', 'door_width': '1.954899968', 'door_height': '2.752683480', 'door_local_x': '0.000000000', 'door_local_z': '5.080275844', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=103
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
