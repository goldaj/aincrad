"""E06538 — Maison-atelier de couture des petits coussins à double couture oblique ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E06538', 'entrance_id': '106538', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+10', 'plan_x': '-609.290000000', 'plan_z': '2784.160000000', 'game_x': '2224.709960938', 'game_y': '0.635360003', 'game_z': '2566.159912109', 'angle_rad': '0.350636651', 'sx': '1.347777744', 'sy': '1.069818616', 'sz': '1.176724127', 'threshold_x': '2222.640458069', 'threshold_z': '2571.818154297', 'outward_x': '-0.343495790', 'outward_z': '0.939154216', 'shell_width': '22.427021655', 'shell_depth': '12.049655062', 'ground_storey_height': '4.096335480', 'upper_storey_height': '3.327135895', 'storeys': '2', 'door_width': '3.045977701', 'door_height': '2.933442645', 'door_local_x': '0.000000000', 'door_local_z': '6.024827531', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=138
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
