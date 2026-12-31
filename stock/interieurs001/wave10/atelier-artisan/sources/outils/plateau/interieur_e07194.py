"""E07194 — Atelier des mini-treillis en pots ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E07194', 'entrance_id': '107194', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+10', 'plan_x': '-2209.040000000', 'plan_z': '2897.040000000', 'game_x': '624.960021973', 'game_y': '0.500000000', 'game_z': '2679.040039062', 'angle_rad': '-0.024958208', 'sx': '1.416111071', 'sy': '0.970327675', 'sz': '1.239655215', 'threshold_x': '625.118416138', 'threshold_z': '2685.385097046', 'outward_x': '0.024955617', 'outward_z': '0.999688560', 'shell_width': '23.564088218', 'shell_depth': '12.694069406', 'ground_storey_height': '3.715384669', 'upper_storey_height': '3.017719070', 'storeys': '2', 'door_width': '3.200411020', 'door_height': '2.660638486', 'door_local_x': '0.000000000', 'door_local_z': '6.347034703', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=181
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
