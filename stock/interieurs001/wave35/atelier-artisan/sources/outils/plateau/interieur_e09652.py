"""E09652 — Maison-atelier de montage des petites boîtes de cuir à deux poignées ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E09652', 'entrance_id': '109652', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+12', 'plan_x': '-2072.190000000', 'plan_z': '3300.370000000', 'game_x': '761.809997559', 'game_y': '0.000000000', 'game_z': '3082.370117188', 'angle_rad': '-0.527263975', 'sx': '1.289999942', 'sy': '1.004635334', 'sz': '0.962068964', 'threshold_x': '764.288512726', 'threshold_z': '3086.626923523', 'outward_x': '0.503170790', 'outward_z': '0.864186991', 'shell_width': '21.465599031', 'shell_depth': '9.851586189', 'ground_storey_height': '4.049685031', 'upper_storey_height': '3.124415889', 'storeys': '2', 'door_width': '2.915399868', 'door_height': '2.754710086', 'door_local_x': '0.000000000', 'door_local_z': '4.925793095', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=302
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
