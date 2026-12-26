import struct,zlib,sys
from pathlib import Path
p=zlib.decompress(Path('update.bin').read_bytes())
i=0
with open('base.apk','rb') as f,open('Dual_Airports_Preview_R8_Structure.apk','wb') as out:
 while i<len(p):
  n,o,l=struct.unpack_from('<III',p,i);i+=12
  out.write(p[i:i+n]);i+=n
  f.seek(o);out.write(f.read(l))
