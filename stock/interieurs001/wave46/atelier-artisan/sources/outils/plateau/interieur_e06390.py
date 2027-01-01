"""E06390 — Maison-atelier de décoration de petites coupelles à double perle ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E06390', 'entrance_id': '106390', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+20_+09', 'plan_x': '2373.190000000', 'plan_z': '2759.390000000', 'game_x': '5207.189941406', 'game_y': '0.669999957', 'game_z': '2541.389892578', 'angle_rad': '0.233525041', 'sx': '0.948888916', 'sy': '1.054265499', 'sz': '0.888793076', 'threshold_x': '5206.136889877', 'threshold_z': '2545.816994324', 'outward_x': '-0.231408314', 'outward_z': '0.972856717', 'shell_width': '15.789511567', 'shell_depth': '9.101241100', 'ground_storey_height': '3.939790170', 'upper_storey_height': '3.278765702', 'storeys': '3', 'door_width': '2.144488951', 'door_height': '2.890795999', 'door_local_x': '0.000000000', 'door_local_z': '4.550620550', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=173
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
