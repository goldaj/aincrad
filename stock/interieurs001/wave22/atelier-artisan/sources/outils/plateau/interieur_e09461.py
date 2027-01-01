"""E09461 — Maison-atelier des petits mobiles de losanges en étoffe ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E09461', 'entrance_id': '109461', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+11', 'plan_x': '-875.450000000', 'plan_z': '3273.230000000', 'game_x': '1958.550048828', 'game_y': '0.029999999', 'game_z': '3055.229980469', 'angle_rad': '-2.803871434', 'sx': '1.184999989', 'sy': '1.059356451', 'sz': '0.827586207', 'threshold_x': '1959.954007416', 'threshold_z': '3051.232091675', 'outward_x': '0.331337898', 'outward_z': '-0.943512161', 'shell_width': '19.718399816', 'shell_depth': '8.474482763', 'ground_storey_height': '3.804149016', 'upper_storey_height': '3.294598563', 'storeys': '3', 'door_width': '2.678099975', 'door_height': '2.904755389', 'door_local_x': '0.000000000', 'door_local_z': '4.237241381', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=338
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
