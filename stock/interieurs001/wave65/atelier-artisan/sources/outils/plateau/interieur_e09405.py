"""E09405 — Maison-atelier de porte-linges à tablette et deux barres ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E09405', 'entrance_id': '109405', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+17_+11', 'plan_x': '1722.200000000', 'plan_z': '3264.960000000', 'game_x': '4556.200195312', 'game_y': '0.042159997', 'game_z': '3046.959960938', 'angle_rad': '0.426209426', 'sx': '1.222777787', 'sy': '1.047474384', 'sz': '1.171551694', 'threshold_x': '4553.720345764', 'threshold_z': '3052.421690063', 'outward_x': '-0.413422314', 'outward_z': '0.910539395', 'shell_width': '20.347022368', 'shell_depth': '11.996689348', 'ground_storey_height': '3.914411774', 'upper_storey_height': '3.257645335', 'storeys': '3', 'door_width': '2.763477798', 'door_height': '2.872174762', 'door_local_x': '0.000000000', 'door_local_z': '5.998344674', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=390
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
