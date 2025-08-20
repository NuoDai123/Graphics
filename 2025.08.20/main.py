from PIL import Image
import numpy as np

# 读入图片并转为 numpy 数组
img = Image.open("../beach.jpg").convert("RGB")
a = np.array(img)

height, width, _ = a.shape

# 双层循环修改像素
for y in range(height):
    for x in range(width):
        r, g, b = a[y, x]  # 取第y行第x列的像素点的RGB色值

        # 变为灰度图 grayscale (worse)
        # mean = (r + g + b) // 3
        # a[y, x] = (mean, mean, mean)

        # 变为灰度图 grayscale (better)
        # gray = r * 0.299 + g * 0.587 + b * 0.114
        # a[y, x] = (gray, gray, gray)

        # if r >= 128 and g >= 128 and b >= 128:
        #     a[y, x] = (255, 255, 255)

        # if r < 128 and g < 128 and b < 128:
        #     a[y, x] = (0, 0, 0)

        # a[y, x] = (r, r, r)

        a[y, x] = (b, b, b)

# 转回图片
result = Image.fromarray(a)
result.show()
