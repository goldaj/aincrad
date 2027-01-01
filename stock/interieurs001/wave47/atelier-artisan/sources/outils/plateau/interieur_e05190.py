"""E05190 — Maison-atelier de montage des petits supports de cartes à double traverse ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E05190', 'entrance_id': '105190', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+09', 'plan_x': '-836.610000000', 'plan_z': '2563.890000000', 'game_x': '1997.390014648', 'game_y': '0.916439950', 'game_z': '2345.889892578', 'angle_rad': '-2.698802612', 'sx': '0.854444451', 'sy': '0.980158985', 'sz': '1.116379279', 'threshold_x': '1999.839044800', 'threshold_z': '2340.725269775', 'outward_x': '0.428462099', 'outward_z': '-0.903559755', 'shell_width': '14.217955672', 'shell_depth': '11.431723820', 'ground_storey_height': '3.519750914', 'upper_storey_height': '3.048294442', 'storeys': '3', 'door_width': '1.931044460', 'door_height': '2.687595936', 'door_local_x': '0.000000000', 'door_local_z': '5.715861910', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=71
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
