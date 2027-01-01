"""E09015 — Maison-atelier de préparation des petites housses à fermoir ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E09015', 'entrance_id': '109015', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+11', 'plan_x': '-2487.970000000', 'plan_z': '3210.560000000', 'game_x': '346.029998779', 'game_y': '0.109999999', 'game_z': '2992.560058594', 'angle_rad': '0.340339219', 'sx': '0.912777770', 'sy': '0.997749805', 'sz': '1.067241402', 'threshold_x': '344.205986023', 'threshold_z': '2997.710911865', 'outward_x': '-0.333806873', 'outward_z': '0.942641486', 'shell_width': '15.188622100', 'shell_depth': '10.928551955', 'ground_storey_height': '4.021929466', 'upper_storey_height': '3.103001895', 'storeys': '2', 'door_width': '2.062877761', 'door_height': '2.735829967', 'door_local_x': '0.000000000', 'door_local_z': '5.464275978', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=333
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
