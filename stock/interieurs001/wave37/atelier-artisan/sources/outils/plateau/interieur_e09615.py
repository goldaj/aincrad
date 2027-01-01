"""E09615 — Maison-atelier de montage des petites broches à deux feuilles et un bourgeon ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E09615', 'entrance_id': '109615', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+06_+12', 'plan_x': '-1291.860000000', 'plan_z': '3295.200000000', 'game_x': '1542.140014648', 'game_y': '0.001200000', 'game_z': '3077.199951172', 'angle_rad': '2.902308000', 'sx': '1.125555543', 'sy': '0.960742772', 'sz': '0.935344805', 'threshold_x': '1541.004992905', 'threshold_z': '3072.547434082', 'outward_x': '-0.237007723', 'outward_z': '-0.971507766', 'shell_width': '18.729244241', 'shell_depth': '9.577930806', 'ground_storey_height': '3.678684073', 'upper_storey_height': '2.987910020', 'storeys': '2', 'door_width': '2.543755528', 'door_height': '2.634356680', 'door_local_x': '0.000000000', 'door_local_z': '4.788965403', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=287
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
