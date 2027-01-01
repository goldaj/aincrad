"""E08130 — Maison-atelier de plateaux avec coupe et tranche oblongue ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E08130', 'entrance_id': '108130', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+11', 'plan_x': '2028.590000000', 'plan_z': '3066.540000000', 'game_x': '4862.589843750', 'game_y': '0.289999992', 'game_z': '2848.540039062', 'angle_rad': '-2.659358183', 'sx': '1.009444457', 'sy': '1.068116784', 'sz': '0.979310353', 'threshold_x': '4864.915168304', 'threshold_z': '2844.097770081', 'outward_x': '0.463759985', 'outward_z': '-0.885960877', 'shell_width': '16.797155757', 'shell_depth': '10.028138011', 'ground_storey_height': '3.835607372', 'upper_storey_height': '3.321843199', 'storeys': '3', 'door_width': '2.281344472', 'door_height': '2.928776222', 'door_local_x': '0.000000000', 'door_local_z': '5.014069005', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=299
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
