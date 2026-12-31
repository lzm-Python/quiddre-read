from pathlib import Path
IDS = [159,1013,39162,20058,3781,3095,61085,75181,75182,70875,72609,1240,1685,524]
for i in IDS:
    t = (Path("_cut8") / ("%d.txt" % i)).read_text(encoding="utf-8")
    print("="*70); print(i)
    print(t[:1500])
    print("...... TAIL ......")
    print(t[-600:])
