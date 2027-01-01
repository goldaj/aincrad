"""E07060 — Maison-atelier de montage des supports de trois billets verticaux ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E07060', 'entrance_id': '107060', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+10', 'plan_x': '1985.450000000', 'plan_z': '2872.600000000', 'game_x': '4819.450195312', 'game_y': '0.529999971', 'game_z': '2654.600097656', 'angle_rad': '-2.941054310', 'sx': '1.389444390', 'sy': '1.118300200', 'sz': '1.253448331', 'threshold_x': '4820.728572311', 'threshold_z': '2648.311055298', 'outward_x': '0.199196915', 'outward_z': '-0.979959483', 'shell_width': '23.120354653', 'shell_depth': '12.835310910', 'ground_storey_height': '4.015816016', 'upper_storey_height': '3.477913620', 'storeys': '3', 'door_width': '3.140144322', 'door_height': '3.066379147', 'door_local_x': '0.000000000', 'door_local_z': '6.417655455', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=230
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
