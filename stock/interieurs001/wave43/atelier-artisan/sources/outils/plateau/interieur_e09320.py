"""E09320 — Maison-atelier de montage des petites boîtes à laine et couvercle ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E09320', 'entrance_id': '109320', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+11', 'plan_x': '-624.080000000', 'plan_z': '3253.440000000', 'game_x': '2209.919921875', 'game_y': '0.058239996', 'game_z': '3035.439941406', 'angle_rad': '0.400204000', 'sx': '1.305000033', 'sy': '1.055598855', 'sz': '0.952586223', 'threshold_x': '2208.019718323', 'threshold_z': '3039.931790771', 'outward_x': '-0.389606230', 'outward_z': '0.920981534', 'shell_width': '21.715200550', 'shell_depth': '9.754482920', 'ground_storey_height': '4.041888016', 'upper_storey_height': '3.282912439', 'storeys': '2', 'door_width': '2.949300075', 'door_height': '2.894452060', 'door_local_x': '0.000000000', 'door_local_z': '4.877241460', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=294
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
