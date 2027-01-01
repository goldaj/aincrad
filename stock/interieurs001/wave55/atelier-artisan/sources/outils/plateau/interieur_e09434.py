"""E09434 — Maison-atelier de petites broches à rosette en cinq pétales ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E09434', 'entrance_id': '109434', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+11', 'plan_x': '-1177.300000000', 'plan_z': '3269.710000000', 'game_x': '1656.699951172', 'game_y': '0.039999999', 'game_z': '3051.709960938', 'angle_rad': '0.483979800', 'sx': '1.382222207', 'sy': '1.079313636', 'sz': '1.263793102', 'threshold_x': '1653.689135437', 'threshold_z': '3057.437431641', 'outward_x': '-0.465305571', 'outward_z': '0.885150114', 'shell_width': '23.000177528', 'shell_depth': '12.941241369', 'ground_storey_height': '4.132691912', 'upper_storey_height': '3.356665407', 'storeys': '2', 'door_width': '3.123822188', 'door_height': '2.959477989', 'door_local_x': '0.000000000', 'door_local_z': '6.470620685', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=289
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
