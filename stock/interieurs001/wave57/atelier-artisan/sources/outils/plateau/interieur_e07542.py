"""E07542 — Maison-atelier de paquets à trois bandes de ficelle ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E07542', 'entrance_id': '107542', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+10', 'plan_x': '1441.710000000', 'plan_z': '2955.390000000', 'game_x': '4275.709960938', 'game_y': '0.420439988', 'game_z': '2737.389892578', 'angle_rad': '-0.355698095', 'sx': '0.906666643', 'sy': '1.069130659', 'sz': '1.015517256', 'threshold_x': '4277.520642090', 'threshold_z': '2742.263874207', 'outward_x': '0.348244847', 'outward_z': '0.937403609', 'shell_width': '15.086932943', 'shell_depth': '10.398896701', 'ground_storey_height': '3.839248197', 'upper_storey_height': '3.324996350', 'storeys': '3', 'door_width': '2.049066614', 'door_height': '2.931556267', 'door_local_x': '0.000000000', 'door_local_z': '5.199448351', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=216
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
