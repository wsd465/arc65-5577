import bpy as b,sys,os
from pathlib import Path
root=Path(sys.argv[sys.argv.index("--")+1]).resolve()
for p in sorted((root/"01_project").glob("SH*.blend")):
 b.ops.wm.open_mainfile(filepath=str(p));s=b.context.scene
 assert (s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage,s.render.fps)==(1920,1080,100,24)
 assert s.frame_start==1 and s.frame_end==240 and s.render.image_settings.file_format=="PNG" and s.render.image_settings.color_depth=="16"
 assert s.rigidbody_world and s.rigidbody_world.point_cache.is_baked
 assert len(list(b.utils.blend_paths(absolute=True)))==0, list(b.utils.blend_paths(absolute=True))
 print("PASS",p.name,"frames=240","cache=baked","external_paths=0",flush=True)
print("PORTABLE_CHECK PASS",len(list((root/"01_project").glob("SH*.blend"))),"scenes")
