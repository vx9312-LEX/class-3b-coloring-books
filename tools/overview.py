"""Side-by-side overview of composed pages: python tools/overview.py out.jpg 5 6 7 11 (BOOK_DIR=book2)."""
import os
import sys

import cv2
import numpy as np

root = os.environ.get("BOOK_DIR", ".")
out, ns = sys.argv[1], [int(x) for x in sys.argv[2:]]
t = []
for n in ns:
    g = cv2.resize(cv2.imread(f"{root}/pages/raw/scene_{n:02d}.png"), (480, 600))
    cv2.putText(g, str(n), (8, 34), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 0, 255), 2)
    cv2.rectangle(g, (0, 0), (479, 599), (0, 0, 0), 2)
    t.append(g)
while len(t) % 4:
    t.append(np.full((600, 480, 3), 255, np.uint8))
cv2.imwrite(out, np.vstack([np.hstack(t[i:i + 4]) for i in range(0, len(t), 4)]), [cv2.IMWRITE_JPEG_QUALITY, 85])
