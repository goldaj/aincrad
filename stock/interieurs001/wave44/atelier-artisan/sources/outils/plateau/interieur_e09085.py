"""E09085 — Maison-atelier de montage des petites maquettes de pont à poutres ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E09085', 'entrance_id': '109085', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+06_+11', 'plan_x': '-1268.770000000', 'plan_z': '3220.950000000', 'game_x': '1565.229980469', 'game_y': '0.099999994', 'game_z': '3002.949951172', 'angle_rad': '-2.640508631', 'sx': '0.809444426', 'sy': '1.042287469', 'sz': '0.823275871', 'threshold_x': '1567.254850616', 'threshold_z': '2999.252982178', 'outward_x': '0.480376576', 'outward_z': '-0.877062338', 'shell_width': '13.469155257', 'shell_depth': '8.430344918', 'ground_storey_height': '3.742854301', 'upper_storey_height': '3.241514028', 'storeys': '3', 'door_width': '1.829344404', 'door_height': '2.857952240', 'door_local_x': '0.000000000', 'door_local_z': '4.215172459', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=339
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
