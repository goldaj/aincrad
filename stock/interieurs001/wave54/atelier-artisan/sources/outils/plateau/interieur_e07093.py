"""E07093 — Maison-atelier de plis à sceau sur ruban croisé ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E07093', 'entrance_id': '107093', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+10', 'plan_x': '830.740000000', 'plan_z': '2879.720000000', 'game_x': '3664.739990234', 'game_y': '0.519999981', 'game_z': '2661.719970703', 'angle_rad': '-0.530754606', 'sx': '1.404444449', 'sy': '1.064006686', 'sz': '1.037931027', 'threshold_x': '3667.429958191', 'threshold_z': '2666.303077393', 'outward_x': '0.506184277', 'outward_z': '0.862425346', 'shell_width': '23.369955625', 'shell_depth': '10.628413717', 'ground_storey_height': '3.820848010', 'upper_storey_height': '3.309060794', 'storeys': '3', 'door_width': '3.174044454', 'door_height': '2.917506334', 'door_local_x': '0.000000000', 'door_local_z': '5.314206858', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=155
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
