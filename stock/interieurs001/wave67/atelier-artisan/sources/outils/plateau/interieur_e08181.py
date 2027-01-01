"""E08181 — Maison-atelier de pains ovales à deux grains sur deux lignes ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E08181', 'entrance_id': '108181', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+11', 'plan_x': '-552.760000000', 'plan_z': '3075.420000000', 'game_x': '2281.239990234', 'game_y': '0.280000001', 'game_z': '2857.419921875', 'angle_rad': '-2.728996791', 'sx': '0.748333319', 'sy': '1.098809958', 'sz': '1.063793085', 'threshold_x': '2283.424023438', 'threshold_z': '2852.430365295', 'outward_x': '0.400988702', 'outward_z': '-0.916082999', 'shell_width': '12.452266427', 'shell_depth': '10.893241188', 'ground_storey_height': '3.945826557', 'upper_storey_height': '3.417298968', 'storeys': '3', 'door_width': '1.691233301', 'door_height': '3.012936903', 'door_local_x': '0.000000000', 'door_local_z': '5.446620594', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=231
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
