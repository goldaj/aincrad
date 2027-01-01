"""E08996 — Maison-atelier de montage des petites pochettes à double languette ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E08996', 'entrance_id': '108996', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+11', 'plan_x': '-889.360000000', 'plan_z': '3207.400000000', 'game_x': '1944.640014648', 'game_y': '0.109999999', 'game_z': '2989.399902344', 'angle_rad': '-2.619913743', 'sx': '0.947777757', 'sy': '1.090753555', 'sz': '1.052586198', 'threshold_x': '1947.325669861', 'threshold_z': '2984.727517700', 'outward_x': '0.498336428', 'outward_z': '-0.866983739', 'shell_width': '15.771021884', 'shell_depth': '10.778482672', 'ground_storey_height': '4.076146036', 'upper_storey_height': '3.392243557', 'storeys': '3', 'door_width': '2.141977732', 'door_height': '2.990846249', 'door_local_x': '0.000000000', 'door_local_z': '5.389241336', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=325
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
