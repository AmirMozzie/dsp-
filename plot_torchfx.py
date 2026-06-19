"""
بازسازی نمودار شکل 2 مقاله TorchFX
مقایسه زمان اجرای فیلترهای IIR و FIR بر اساس تعداد کانال‌ها
داده‌ها برگرفته از جدول 2 (FIR) و جدول 3 (IIR) مقاله، برای سیگنال 600 ثانیه‌ای
"""

import matplotlib.pyplot as plt
import numpy as np

# تعداد کانال‌ها
channels = [1, 2, 4, 8, 12]

# داده‌های جدول 2 - فیلتر FIR - سیگنال 600 ثانیه
fir_gpu = [0.064427, 0.129250, 0.254230, 0.508825, 0.785939]
fir_cpu = [4.676215, 4.567576, 4.843752, 5.179805, 10.173771]
fir_scipy = [2.635783, 5.213626, 10.236919, 20.946205, 31.074807]

# داده‌های جدول 3 - فیلتر IIR - سیگنال 600 ثانیه
iir_gpu = [0.001063, 0.001111, 0.001095, 0.001245, 2.466622]
iir_cpu = [1.465892, 1.888490, 2.641203, 4.251984, 7.079701]
iir_scipy = [0.840227, 1.686797, 3.373638, 6.886340, 10.335053]

# ساخت دو نمودار کنار هم (مثل شکل 2 مقاله)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

x = np.arange(len(channels))
width = 0.25

# نمودار IIR (سمت چپ)
ax1.bar(x - width, iir_gpu, width, label="GPU", color="#1f77b4")
ax1.bar(x, iir_cpu, width, label="CPU", color="#ff7f0e")
ax1.bar(x + width, iir_scipy, width, label="SCIPY", color="#2ca02c")
ax1.set_xlabel("Number of channels")
ax1.set_ylabel("Execution time (s)")
ax1.set_title("IIR filter")
ax1.set_xticks(x)
ax1.set_xticklabels(channels)
ax1.legend(title="Method")

# نمودار FIR (سمت راست)
ax2.bar(x - width, fir_gpu, width, label="GPU", color="#1f77b4")
ax2.bar(x, fir_cpu, width, label="CPU", color="#ff7f0e")
ax2.bar(x + width, fir_scipy, width, label="SCIPY", color="#2ca02c")
ax2.set_xlabel("Number of channels")
ax2.set_ylabel("Execution time (s)")
ax2.set_title("FIR filter")
ax2.set_xticks(x)
ax2.set_xticklabels(channels)
ax2.legend(title="Method")

plt.suptitle("Comparison of average execution time vs number of channels (signal length = 600s)")
plt.tight_layout()
plt.savefig("/mnt/user-data/outputs/torchfx_iir_fir_comparison.png", dpi=200)
plt.show()
