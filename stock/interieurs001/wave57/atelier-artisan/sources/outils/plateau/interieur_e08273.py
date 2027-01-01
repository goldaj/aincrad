"""E08273 — Maison-atelier de tartes à trois perles et feuille centrale ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E08273', 'entrance_id': '108273', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+11', 'plan_x': '1065.230000000', 'plan_z': '3092.280000000', 'game_x': '3899.229980469', 'game_y': '0.259999990', 'game_z': '2874.280029297', 'angle_rad': '-0.231430641', 'sx': '1.367222267', 'sy': '1.030208349', 'sz': '1.168965490', 'threshold_x': '3900.602785339', 'threshold_z': '2880.105565186', 'outward_x': '0.229370257', 'outward_z': '0.973339245', 'shell_width': '22.750578523', 'shell_depth': '11.970206615', 'ground_storey_height': '3.944667769', 'upper_storey_height': '3.203947966', 'storeys': '2', 'door_width': '3.089922323', 'door_height': '2.824831294', 'door_local_x': '0.000000000', 'door_local_z': '5.985103308', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=237
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
