"""E07201 — Maison-atelier de montage des petits cadres à liste de notes ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E07201', 'entrance_id': '107201', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+10', 'plan_x': '-2146.780000000', 'plan_z': '2897.820000000', 'game_x': '687.219970703', 'game_y': '0.500000000', 'game_z': '2679.820068359', 'angle_rad': '0.034208456', 'sx': '1.235555509', 'sy': '0.990909576', 'sz': '1.181034475', 'threshold_x': '687.013156071', 'threshold_z': '2685.863427124', 'outward_x': '-0.034201784', 'outward_z': '0.999414948', 'shell_width': '20.559643668', 'shell_depth': '12.093793028', 'ground_storey_height': '3.994356503', 'upper_storey_height': '3.081728783', 'storeys': '2', 'door_width': '2.792355450', 'door_height': '2.717074059', 'door_local_x': '0.000000000', 'door_local_z': '6.046896514', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=177
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
