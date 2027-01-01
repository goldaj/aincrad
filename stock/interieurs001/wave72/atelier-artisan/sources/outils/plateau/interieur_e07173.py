"""E07173 — Maison-atelier de cadres à tissage à deux bandes en losange ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E07173', 'entrance_id': '107173', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+10', 'plan_x': '1951.540000000', 'plan_z': '2893.700000000', 'game_x': '4785.540039062', 'game_y': '0.507200003', 'game_z': '2675.699951172', 'angle_rad': '-2.924997304', 'sx': '1.321666694', 'sy': '0.991017938', 'sz': '1.095689648', 'threshold_x': '4786.745645676', 'threshold_z': '2670.221097412', 'outward_x': '0.214905775', 'outward_z': '-0.976634787', 'shell_width': '21.992533782', 'shell_depth': '11.219862000', 'ground_storey_height': '3.558745414', 'upper_storey_height': '3.082065786', 'storeys': '3', 'door_width': '2.986966728', 'door_height': '2.717371185', 'door_local_x': '0.000000000', 'door_local_z': '5.609931000', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=202
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
