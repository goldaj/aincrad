"""E07149 — Maison-atelier de préparation des plis à deux cachets ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E07149', 'entrance_id': '107149', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+05_+10', 'plan_x': '-1536.110000000', 'plan_z': '2889.550000000', 'game_x': '1297.890014648', 'game_y': '0.509999990', 'game_z': '2671.550048828', 'angle_rad': '0.360235965', 'sx': '0.745555570', 'sy': '1.061066508', 'sz': '1.014655141', 'threshold_x': '1296.058790741', 'threshold_z': '2676.411632996', 'outward_x': '-0.352495062', 'outward_z': '0.935813673', 'shell_width': '12.406044685', 'shell_depth': '10.390068646', 'ground_storey_height': '3.965205541', 'upper_storey_height': '3.299916841', 'storeys': '3', 'door_width': '1.684955588', 'door_height': '2.909444366', 'door_local_x': '0.000000000', 'door_local_z': '5.195034323', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=211
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
