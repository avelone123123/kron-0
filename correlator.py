import sys
_=lambda s,n:(lambda a:[a.append((a[-1]*1664525+1013904223)&0xFFFFFFFF)for _ in range(n)]and[(v>>16)&255 for v in a[1:]])([s&0xFFFFFFFF])
__=bytes([103, 110, 53, 188, 234, 201, 107, 220, 205, 246, 255, 86, 200, 108, 225])
___=int((sys.argv[1]if len(sys.argv)>1 else input()).strip())
____=bytes(x^y for x,y in zip(_(___,15),__)).decode("latin1")
_____=bytes(_(___^320439296,8)).hex().upper()
print(f"COORD={____}\nKEY_R={_____}")
