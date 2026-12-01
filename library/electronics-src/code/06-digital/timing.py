"""The fastest clock between two flip-flops, and the hold-time check."""
t_cq, t_su = 5.0, 2.0  # ns: clock to output, and setup time
for t_pd in (3.0, 8.0, 20.0, 43.0):
    period = t_cq + t_pd + t_su
    print(f"logic delay {t_pd:4.1f} ns: period at least {period:4.1f} ns, f_max {1e3 / period:6.1f} MHz")
for name, cq, pd_min, hold in (("slow flip-flops", 5.0, 0.0, 1.0), ("fast flip-flops, a wire between", 0.3, 0.0, 0.5),
                               ("the same with a buffer added", 0.3, 0.4, 0.5)):
    verdict = "met" if cq + pd_min >= hold else "violated"
    print(f"{name}: t_cq + t_pd,min = {cq + pd_min:.1f} ns against t_h {hold:.1f} ns, hold {verdict}")
