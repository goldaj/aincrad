"""E07184 — Maison-atelier de fabrication de petites poches textiles ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E07184', 'entrance_id': '107184', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+10', 'plan_x': '-1794.920000000', 'plan_z': '2896.070000000', 'game_x': '1039.079956055', 'game_y': '0.500000000', 'game_z': '2678.070068359', 'angle_rad': '-2.470688106', 'sx': '1.011666686', 'sy': '1.070883036', 'sz': '0.973275846', 'threshold_x': '1042.177968140', 'threshold_z': '2674.166950684', 'outward_x': '0.621694737', 'outward_z': '-0.783259634', 'shell_width': '16.834133651', 'shell_depth': '9.966344660', 'ground_storey_height': '3.845540981', 'upper_storey_height': '3.330446241', 'storeys': '3', 'door_width': '2.286366710', 'door_height': '2.936361284', 'door_local_x': '0.000000000', 'door_local_z': '4.983172330', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=127
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
