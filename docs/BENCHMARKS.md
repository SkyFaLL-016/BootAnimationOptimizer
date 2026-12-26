# Benchmarks

One measured before/after comparison on SM-E625F: 45.696 s versus 19.547 s (26.149 s saved, 57.22%). Android bootstat excludes unreported bootloader time. Before the fix, exit was requested by 17.43 s and animation stopped by 47.36 s in a separate boot. After the fix, sf_stop_bootanim was 19.127 s and no WindowManager boot timeout appeared in the captured log. Results are not guaranteed on other devices.
