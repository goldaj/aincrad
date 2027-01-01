"""E08868 — Maison-atelier de sculpture des petits poissons ronds à queue en arc ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E08868', 'entrance_id': '108868', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+11', 'plan_x': '-1105.720000000', 'plan_z': '3188.100000000', 'game_x': '1728.280029297', 'game_y': '0.140000001', 'game_z': '2970.100097656', 'angle_rad': '0.452563870', 'sx': '0.955555571', 'sy': '1.029680371', 'sz': '0.960344804', 'threshold_x': '1726.129974365', 'threshold_z': '2974.522066956', 'outward_x': '-0.437272731', 'outward_z': '0.899328949', 'shell_width': '15.900444706', 'shell_depth': '9.833930789', 'ground_storey_height': '3.942646142', 'upper_storey_height': '3.202305955', 'storeys': '2', 'door_width': '2.159555591', 'door_height': '2.823383578', 'door_local_x': '0.000000000', 'door_local_z': '4.916965395', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=294
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
