"""E07911 — Maison-atelier de préparation des assiettes de petits légumes ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E07911', 'entrance_id': '107911', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+10', 'plan_x': '-828.120000000', 'plan_z': '3025.360000000', 'game_x': '2005.880004883', 'game_y': '0.340000004', 'game_z': '2807.360107422', 'angle_rad': '0.378387376', 'sx': '1.423888948', 'sy': '1.069049597', 'sz': '1.238793129', 'threshold_x': '2003.536898651', 'threshold_z': '2813.254061279', 'outward_x': '-0.369422401', 'outward_z': '0.929261583', 'shell_width': '23.693512089', 'shell_depth': '12.685241643', 'ground_storey_height': '3.995038343', 'upper_storey_height': '3.324744246', 'storeys': '3', 'door_width': '3.217989022', 'door_height': '2.931333994', 'door_local_x': '0.000000000', 'door_local_z': '6.342620822', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=274
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
