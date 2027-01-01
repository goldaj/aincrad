"""E09811 — Maison-atelier de petits étendoirs à traverses en diagonale ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E09811', 'entrance_id': '109811', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+01_+12', 'plan_x': '-2372.160000000', 'plan_z': '3324.220000000', 'game_x': '461.839996338', 'game_y': '-0.029999999', 'game_z': '3106.219970703', 'angle_rad': '-2.824815399', 'sx': '0.777222232', 'sy': '1.029868603', 'sz': '1.222413763', 'threshold_x': '463.789635925', 'threshold_z': '3100.272621460', 'outward_x': '0.311505788', 'outward_z': '-0.950244255', 'shell_width': '12.932977946', 'shell_depth': '12.517516933', 'ground_storey_height': '3.943366880', 'upper_storey_height': '3.202891355', 'storeys': '2', 'door_width': '1.756522245', 'door_height': '2.823899709', 'door_local_x': '0.000000000', 'door_local_z': '6.258758466', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=311
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
