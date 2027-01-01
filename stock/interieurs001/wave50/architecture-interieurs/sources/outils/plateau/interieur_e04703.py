"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04703'
SCENE='E04703'
ROW={'origin': 'E04703', 'entrance_id': '104703', 'model': 'Cite0', 'sx': '1.334444435', 'sy': '0.982772768', 'sz': '0.857758628', 'shell_width': '22.205155399', 'shell_depth': '8.783448354', 'ground_storey_height': '3.763036927', 'upper_storey_height': '3.056423307', 'storeys': '2', 'door_width': '3.015844423', 'door_height': '2.694762929', 'door_local_x': '0.000000000', 'threshold_x': '3001.680967102', 'threshold_z': '2262.651156311', 'outward_x': '0.321274194', 'outward_z': '-0.946986215'}
PROFILE=['Cercle des veilles de quartier', 'Cercle des veilles de quartier', 'occupants partagent formes et lettres', 'cercle_des_veilles_de_quartier', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:bell:ledgeropen']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
