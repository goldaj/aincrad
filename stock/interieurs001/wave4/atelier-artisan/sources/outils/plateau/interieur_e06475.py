"""E06475 — Plateaux gravés de service ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E06475', 'entrance_id': '106475', 'model': 'Rue6', 'bank': 'ville', 'role_hint': 'Cuivre', 'roof': 'ardoise', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+09', 'plan_x': '794.760000000', 'plan_z': '2773.060000000', 'game_x': '3628.760009766', 'game_y': '0.649999976', 'game_z': '2555.060058594', 'angle_rad': '2.671924574', 'sx': '1.416111108', 'sy': '0.972718477', 'sz': '0.899137916', 'threshold_x': '3626.676471100', 'threshold_z': '2550.954955444', 'outward_x': '-0.452590331', 'outward_z': '-0.891718561', 'shell_width': '23.564088845', 'shell_depth': '9.207172256', 'ground_storey_height': '3.640885260', 'upper_storey_height': '3.025154464', 'storeys': '3', 'door_width': '3.054551661', 'door_height': '2.596185616', 'door_local_x': '0.000000000', 'door_local_z': '4.603586128', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=161
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
