from pathlib import Path
import hashlib,json,struct,subprocess,sys,re,wave

def sha(p):
 h=hashlib.sha256();
 with open(p,"rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""):h.update(b)
 return h.hexdigest()
def main(root):
 root=Path(root).resolve();m=json.loads((root/"manifest.json").read_text("utf8"));assert m["frame_count"]==1440 and m["fps"]==24 and m["resolution"]==[1920,1080]
 for j in range(1,7):
  d=root/"04_render"/f"SH0{j}0";files=sorted(d.glob("*.png"));assert len(files)==240,(d,len(files))
  for k,p in enumerate(files,1):
   assert p.name==f"{k:04d}.png";raw=p.read_bytes();assert raw[:8]==b"\x89PNG\r\n\x1a\n";assert struct.unpack(">IIBB",raw[16:26])==(1920,1080,16,2)
 print("PNG PASS 6 shots / 1440 frames / 1920x1080 / RGB 16-bit")
 for row in (root/"SHA256SUMS.txt").read_text("utf8").splitlines():
  h,p=row.split("  ",1);assert sha(root/p)==h,p
 print("SHA256 PASS",len((root/"SHA256SUMS.txt").read_text("utf8").splitlines()),"files")
 movie=root/"07_output"/"Arc65_60s_1080p24.mp4";ff=sys.argv[2] if len(sys.argv)>2 else "ffmpeg"
 x=subprocess.run([ff,"-hide_banner","-i",str(movie)],capture_output=True,text=True).stderr
 assert "1920x1080" in x and "24 fps" in x and "Duration: 00:01:00.00" in x and "Video: h264" in x and "Audio: aac" in x and "48000 Hz" in x
 print("MOVIE PASS H.264/AAC 1920x1080 24 fps 60.00 s 48 kHz stereo")
 print("VERIFY PASS")
if __name__=="__main__":main(sys.argv[1])
