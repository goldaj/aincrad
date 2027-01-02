"""E08482 — Maison-atelier de porte-registres à deux pieds et tablette inclinée à tringle ; invention non canonique, recette métier v77."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v77 import construire_candidat,run
ROW={'origin': 'E08482', 'entrance_id': '108482', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+11', 'plan_x': '-908.760000000', 'plan_z': '3128.180000000', 'game_x': '1925.239990234', 'game_y': '0.209999993', 'game_z': '2910.179931641', 'angle_rad': '-2.683269178', 'sx': '0.801666664', 'sy': '1.074829102', 'sz': '1.041379287', 'threshold_x': '1927.599047089', 'threshold_z': '2905.398341675', 'outward_x': '0.442445230', 'outward_z': '-0.896795528', 'shell_width': '13.339733289', 'shell_depth': '10.663723898', 'ground_storey_height': '3.859711304', 'upper_storey_height': '3.342718506', 'storeys': '3', 'door_width': '1.811766661', 'door_height': '2.947181396', 'door_local_x': '0.000000000', 'door_local_z': '5.331861949', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=197
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
