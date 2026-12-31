#!/usr/bin/env bash
# Rebuilds every image in tour/ from the 3D scene. Took about 2.5 hours on 4 CPU cores.
# Needs: pip install bpy==5.2.6 pillow   (bpy is Blender as a Python package)
set -euo pipefail
cd "$(dirname "$0")"
PY=${PY:-python3}
mkdir -p renders
# Free CC0 models, textures and skies from Poly Haven
$PY fetch.py 8k h:lighthouse_top
$PY fetch.py 4k m:alarm_clock_01 m:book_encyclopedia_set_01 m:brass_candleholders m:brass_goblets m:brass_vase_01 m:brass_vase_03 m:ceramic_vase_01 m:ceramic_vase_03 m:coffee_table_round_01 m:horse_statue_01 m:island_tree_01 m:island_tree_02 m:jug_01 m:mid_century_lounge_chair m:modern_arm_chair_01 m:modern_ceiling_lamp_01 m:modern_wooden_cabinet m:outdoor_table_chair_set_01 m:potted_plant_01 m:potted_plant_02 m:potted_plant_04 m:shrub_03 m:side_table_01 m:side_table_tall_01 m:tree_small_02 m:wooden_bowl_01 m:wooden_stool_01 t:aerial_grass_rock t:coast_sand_01 t:concrete_wall_008 t:curly_teddy_natural t:european_walnut_veneer_04 t:herringbone_parquet t:leafy_grass t:marble_01 t:oak_veneer_01 t:plastered_wall_04 t:poly_wool_herringbone t:rectangular_paving t:rough_linen h:kloppenheim_06_puresky
# The cloth-simulated cushions and bedding are included as soft_*.blend.
# To simulate them again: $PY cloth.py bags; $PY cloth.py bed
$PY apt.py -- final doll 2000 1500 48 doll.png > renders/doll.log
$PY tower.py -- 0 36 1 1440 810 22 t_ > renders/tower.log
for r in living bedroom bathroom kitchen terrace; do $PY apt.py -- final p_$r 5120 2560 28 $r.png; done
$PY pack.py
