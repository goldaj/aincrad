"""E09646 — Maison-atelier de montage de petits paniers à pan latéral ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E09646', 'entrance_id': '109646', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+00_+12', 'plan_x': '-2657.890000000', 'plan_z': '3299.230000000', 'game_x': '176.110000610', 'game_y': '0.000000000', 'game_z': '3081.229980469', 'angle_rad': '-2.568426507', 'sx': '0.763333323', 'sy': '1.010213137', 'sz': '0.959482746', 'threshold_x': '178.774052429', 'threshold_z': '3077.102512512', 'outward_x': '0.542294922', 'outward_z': '-0.840188204', 'shell_width': '12.701866487', 'shell_depth': '9.825103323', 'ground_storey_height': '3.775166492', 'upper_storey_height': '3.141762855', 'storeys': '3', 'door_width': '1.725133309', 'door_height': '2.770004421', 'door_local_x': '0.000000000', 'door_local_z': '4.912551661', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=340
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
