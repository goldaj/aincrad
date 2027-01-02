"""E09502 — Maison-atelier de maquettes de ponts piétons à trois arches et bordure basse ; invention non canonique, recette métier v77."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v77 import construire_candidat,run
ROW={'origin': 'E09502', 'entrance_id': '109502', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+11', 'plan_x': '-2032.080000000', 'plan_z': '3279.420000000', 'game_x': '801.919982910', 'game_y': '0.020000000', 'game_z': '3061.419921875', 'angle_rad': '2.635796224', 'sx': '0.821111094', 'sy': '1.129294038', 'sz': '1.141379338', 'threshold_x': '799.088606567', 'threshold_z': '3056.307776184', 'outward_x': '-0.484504302', 'outward_z': '-0.874788878', 'shell_width': '13.663288597', 'shell_depth': '11.687724425', 'ground_storey_height': '4.055294890', 'upper_storey_height': '3.512104458', 'storeys': '3', 'door_width': '1.855711072', 'door_height': '3.096524252', 'door_local_x': '0.000000000', 'door_local_z': '5.843862213', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=302
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
