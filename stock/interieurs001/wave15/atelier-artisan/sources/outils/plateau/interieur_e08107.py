"""E08107 — Atelier des petits pots à crème et fruit ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E08107', 'entrance_id': '108107', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+11', 'plan_x': '-2217.890000000', 'plan_z': '3062.550000000', 'game_x': '616.109985352', 'game_y': '0.299999982', 'game_z': '2844.550048828', 'angle_rad': '0.040840706', 'sx': '1.337222199', 'sy': '0.982593834', 'sz': '1.256896610', 'threshold_x': '615.847235794', 'threshold_z': '2850.979993286', 'outward_x': '-0.040829354', 'outward_z': '0.999166134', 'shell_width': '22.251377384', 'shell_depth': '12.870621285', 'ground_storey_height': '3.762351792', 'upper_storey_height': '3.055866825', 'storeys': '2', 'door_width': '3.022122169', 'door_height': '2.694272294', 'door_local_x': '0.000000000', 'door_local_z': '6.435310642', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=276
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
