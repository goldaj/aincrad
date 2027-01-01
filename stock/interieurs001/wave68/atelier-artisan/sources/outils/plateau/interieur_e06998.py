"""E06998 — Maison-atelier de bobines à double bague et fil en biais ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E06998', 'entrance_id': '106998', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+10', 'plan_x': '-1607.040000000', 'plan_z': '2862.670000000', 'game_x': '1226.959960938', 'game_y': '0.541319966', 'game_z': '2644.669921875', 'angle_rad': '0.388859369', 'sx': '0.697777784', 'sy': '1.089937449', 'sz': '1.187930993', 'threshold_x': '1224.653994446', 'threshold_z': '2650.298043823', 'outward_x': '-0.379133188', 'outward_z': '0.925342113', 'shell_width': '11.611022332', 'shell_depth': '12.164413364', 'ground_storey_height': '3.913965378', 'upper_storey_height': '3.389705465', 'storeys': '3', 'door_width': '1.576977793', 'door_height': '2.988608484', 'door_local_x': '0.000000000', 'door_local_z': '6.082206682', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=135
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
