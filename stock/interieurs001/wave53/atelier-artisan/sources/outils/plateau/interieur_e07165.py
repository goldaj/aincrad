"""E07165 — Maison-atelier de paquets de feuillets à scellement ovale ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E07165', 'entrance_id': '107165', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+17_+10', 'plan_x': '1725.190000000', 'plan_z': '2892.230000000', 'game_x': '4559.189941406', 'game_y': '0.509999990', 'game_z': '2674.229980469', 'angle_rad': '-2.930582356', 'sx': '0.711666687', 'sy': '0.988516927', 'sz': '1.118965482', 'threshold_x': '4560.389890137', 'threshold_z': '2668.627949829', 'outward_x': '0.209447896', 'outward_z': '-0.977819809', 'shell_width': '11.842133672', 'shell_depth': '11.458206534', 'ground_storey_height': '3.785031313', 'upper_storey_height': '3.074287642', 'storeys': '2', 'door_width': '1.608366713', 'door_height': '2.710513413', 'door_local_x': '0.000000000', 'door_local_z': '5.729103267', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=227
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
