"""E05446 — Maison-atelier de lampes à coupelle ajourée et petit bouton ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E05446', 'entrance_id': '105446', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+09', 'plan_x': '1986.870000000', 'plan_z': '2605.250000000', 'game_x': '4820.870117188', 'game_y': '0.860999942', 'game_z': '2387.250000000', 'angle_rad': '-2.859896511', 'sx': '0.800555544', 'sy': '1.166029692', 'sz': '0.856034502', 'threshold_x': '4822.088498154', 'threshold_z': '2383.039853821', 'outward_x': '0.277985338', 'outward_z': '-0.960585317', 'shell_width': '13.321244249', 'shell_depth': '8.765793296', 'ground_storey_height': '4.187212623', 'upper_storey_height': '3.626352341', 'storeys': '3', 'door_width': '1.809255529', 'door_height': '3.197253415', 'door_local_x': '0.000000000', 'door_local_z': '4.382896648', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=69
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
