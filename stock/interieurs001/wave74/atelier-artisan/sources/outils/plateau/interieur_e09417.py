"""E09417 — Maison-atelier de maquettes de porches à deux cintres et barre de faîte ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E09417', 'entrance_id': '109417', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+14_+11', 'plan_x': '975.680000000', 'plan_z': '3267.040000000', 'game_x': '3809.679931641', 'game_y': '0.039999999', 'game_z': '3049.040039062', 'angle_rad': '2.572091742', 'sx': '1.262777795', 'sy': '1.124627829', 'sz': '0.942241377', 'threshold_x': '3807.078625183', 'threshold_z': '3044.977177734', 'outward_x': '-0.539211799', 'outward_z': '-0.842170194', 'shell_width': '21.012622507', 'shell_depth': '9.648551696', 'ground_storey_height': '4.038538532', 'upper_storey_height': '3.497592547', 'storeys': '3', 'door_width': '2.853877816', 'door_height': '3.083729506', 'door_local_x': '0.000000000', 'door_local_z': '4.824275848', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=283
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
