"""E08495 — Maison-atelier de sculpture des petits chats à museau et queue ronde ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E08495', 'entrance_id': '108495', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+11', 'plan_x': '633.930000000', 'plan_z': '3129.960000000', 'game_x': '3467.929931641', 'game_y': '0.209999993', 'game_z': '2911.959960938', 'angle_rad': '2.972121177', 'sx': '1.198333321', 'sy': '1.081495285', 'sz': '1.094827615', 'threshold_x': '3466.984497147', 'threshold_z': '2906.434747925', 'outward_x': '-0.168661421', 'outward_z': '-0.985674046', 'shell_width': '19.940266456', 'shell_depth': '11.211034782', 'ground_storey_height': '4.141045446', 'upper_storey_height': '3.363450336', 'storeys': '2', 'door_width': '2.708233305', 'door_height': '2.965460072', 'door_local_x': '0.000000000', 'door_local_z': '5.605517391', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=309
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
