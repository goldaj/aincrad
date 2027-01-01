"""E08831 — Maison-atelier de maquettes de porches à deux cintres et linteau ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E08831', 'entrance_id': '108831', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+11', 'plan_x': '1966.800000000', 'plan_z': '3182.220000000', 'game_x': '4800.799804688', 'game_y': '0.149999991', 'game_z': '2964.219970703', 'angle_rad': '-2.728822306', 'sx': '1.085555573', 'sy': '1.024397016', 'sz': '0.956896553', 'threshold_x': '4802.765155945', 'threshold_z': '2959.732138672', 'outward_x': '0.401148538', 'outward_z': '-0.916013019', 'shell_width': '18.063644732', 'shell_depth': '9.798620700', 'ground_storey_height': '3.678609683', 'upper_storey_height': '3.185874718', 'storeys': '3', 'door_width': '2.453355595', 'door_height': '2.808896617', 'door_local_x': '0.000000000', 'door_local_z': '4.899310350', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=279
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
