"""E09789 — Maison-atelier de fabrication des petites maquettes de porche à double linteau ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E09789', 'entrance_id': '109789', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+12', 'plan_x': '1242.250000000', 'plan_z': '3320.950000000', 'game_x': '4076.250000000', 'game_y': '-0.021800000', 'game_z': '3102.949951172', 'angle_rad': '-2.857453036', 'sx': '1.317777740', 'sy': '1.026222348', 'sz': '1.253448277', 'threshold_x': '4078.049071960', 'threshold_z': '3096.789623413', 'outward_x': '0.280331671', 'outward_z': '-0.959903200', 'shell_width': '21.927821589', 'shell_depth': '12.835310361', 'ground_storey_height': '3.834992915', 'upper_storey_height': '3.191551503', 'storeys': '3', 'door_width': '2.978177692', 'door_height': '2.813901679', 'door_local_x': '0.000000000', 'door_local_z': '6.417655180', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=408
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
