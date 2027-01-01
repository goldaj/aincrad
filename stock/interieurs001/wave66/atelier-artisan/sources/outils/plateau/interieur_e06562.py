"""E06562 — Maison-atelier de cadres à tissage à deux bandes parallèles ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E06562', 'entrance_id': '106562', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+10', 'plan_x': '1974.550000000', 'plan_z': '2788.050000000', 'game_x': '4808.549804688', 'game_y': '0.629999995', 'game_z': '2570.050048828', 'angle_rad': '-2.828131507', 'sx': '1.030000003', 'sy': '1.043653369', 'sz': '1.168965489', 'threshold_x': '4810.395328979', 'threshold_z': '2564.356587524', 'outward_x': '0.308352968', 'outward_z': '-0.951272015', 'shell_width': '17.139200046', 'shell_depth': '11.970206603', 'ground_storey_height': '3.747759248', 'upper_storey_height': '3.245761977', 'storeys': '3', 'door_width': '2.327800006', 'door_height': '2.861697538', 'door_local_x': '0.000000000', 'door_local_z': '5.985103301', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=173
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
