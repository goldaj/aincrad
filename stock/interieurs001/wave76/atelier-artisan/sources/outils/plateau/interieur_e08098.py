"""E08098 — Maison-atelier de pupitres à tablette penchée et jambage unique ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E08098', 'entrance_id': '108098', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+11', 'plan_x': '-2039.550000000', 'plan_z': '3061.200000000', 'game_x': '794.450012207', 'game_y': '0.299999982', 'game_z': '2843.199951172', 'angle_rad': '3.119252440', 'sx': '0.884444457', 'sy': '1.162146688', 'sz': '0.957758642', 'threshold_x': '794.340471067', 'threshold_z': '2838.297450562', 'outward_x': '-0.022338355', 'outward_z': '-0.999750468', 'shell_width': '14.717155757', 'shell_depth': '9.807448495', 'ground_storey_height': '4.173268755', 'upper_storey_height': '3.614276198', 'storeys': '3', 'door_width': '1.998844472', 'door_height': '3.186606217', 'door_local_x': '0.000000000', 'door_local_z': '4.903724248', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=201
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
