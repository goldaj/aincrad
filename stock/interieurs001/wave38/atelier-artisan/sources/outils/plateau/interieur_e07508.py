"""E07508 — Maison-atelier de montage des porte-cartes à cadre de bois ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E07508', 'entrance_id': '107508', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+10', 'plan_x': '-1779.230000000', 'plan_z': '2950.330000000', 'game_x': '1054.770019531', 'game_y': '0.429999977', 'game_z': '2732.330078125', 'angle_rad': '-2.527236783', 'sx': '0.927777765', 'sy': '1.105268955', 'sz': '1.212068938', 'threshold_x': '1058.347239075', 'threshold_z': '2727.259046021', 'outward_x': '0.576432295', 'outward_z': '-0.817144914', 'shell_width': '15.438222008', 'shell_depth': '12.411585921', 'ground_storey_height': '4.130390086', 'upper_storey_height': '3.437386451', 'storeys': '3', 'door_width': '2.096777749', 'door_height': '3.030647475', 'door_local_x': '0.000000000', 'door_local_z': '6.205792960', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=193
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
