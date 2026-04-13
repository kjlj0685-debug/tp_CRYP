
import cv2
import numpy as np

# قراءة الصورة
img = cv2.imread("encoded.png", 0)

# كشف الحواف
edges = cv2.Canny(img, 100, 200)

# إنشاء صورة سوداء
dots = np.zeros_like(edges)

# تحويل الحواف إلى نقاط (كل 5 بكسل)
for i in range(0, edges.shape[0], 5):
    for j in range(0, edges.shape[1], 5):
        if edges[i, j] != 0:
            dots[i, j] = 255  # نقطة بيضاء

# حفظ النتيجة
cv2.imwrite("dots.png", dots)

print("Dots image saved ✔")