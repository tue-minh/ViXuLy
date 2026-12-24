#!/usr/bin/env python3
"""Sinh 4 hình kỹ thuật (PNG, 300 DPI) cho báo cáo vào report/figures/.

Chạy:  python tools/generate_figures.py
Hình được thiết kế để đặt ở bề rộng 15,5 cm trong trang A4 (chữ >= 6,5 pt).
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle

OUT_DIR = Path(__file__).resolve().parent.parent / "report" / "figures"

NAVY, STEEL, SOFT = "#1F4E79", "#2E75B6", "#D9E2F3"
TEAL, AMBER, RED, GRAY = "#2A7B7B", "#BF8F00", "#C00000", "#F2F4F8"
INK = "#1A1A1A"

plt.rcParams.update({
    "font.family": "DejaVu Sans",  # có đủ dấu tiếng Việt
    "font.size": 9,
    "axes.unicode_minus": False,
    "savefig.dpi": 300,
})


# ----------------------------------------------------------------- helpers
def canvas(w_in, h_in):
    """Khung vẽ 1 đơn vị dữ liệu = 0,1 inch, hệ trục gốc ở góc dưới trái."""
    fig = plt.figure(figsize=(w_in, h_in))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w_in * 10)
    ax.set_ylim(0, h_in * 10)
    ax.axis("off")
    return fig, ax


def save(fig, name):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUT_DIR / name
    fig.savefig(path, dpi=300, facecolor="white")
    plt.close(fig)
    print("wrote", path.relative_to(OUT_DIR.parent.parent))


def rbox(ax, x, y, w, h, fc, ec, lw=1.3, r=0.8, z=1, ls="-"):
    patch = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                           fc=fc, ec=ec, lw=lw, ls=ls, zorder=z)
    ax.add_patch(patch)
    return patch


def block(ax, x, y, w, h, title, lines, color, size=8.5, head=3.8):
    """Khối có dải tiêu đề màu và các dòng chữ căn trái."""
    frame = rbox(ax, x, y, w, h, GRAY, color, lw=1.6)
    strip = Rectangle((x, y + h - head), w, head, fc=color, ec="none", zorder=2)
    ax.add_patch(strip)
    strip.set_clip_path(frame)
    ax.text(x + w / 2, y + h - head / 2, title, ha="center", va="center",
            color="white", fontsize=size + 0.5, fontweight="bold", zorder=3)
    for i, line in enumerate(lines):
        ax.text(x + 1.3, y + h - head - 2.1 - i * 2.2, line, ha="left", va="center",
                color=INK, fontsize=size, zorder=3)


def node(ax, cx, cy, w, h, text, fc=SOFT, ec=NAVY, size=8.5, bold=False, lw=1.3, color=INK):
    rbox(ax, cx - w / 2, cy - h / 2, w, h, fc, ec, lw=lw, z=2)
    ax.text(cx, cy, text, ha="center", va="center", fontsize=size, color=color,
            fontweight="bold" if bold else "normal", linespacing=1.25, zorder=3)


def arrow(ax, pts, color=NAVY, lw=1.4, both=False, dashed=False, head=True):
    """Mũi tên trực giao qua danh sách điểm pts; đầu mũi tên ở điểm cuối."""
    ls = (0, (4, 3)) if dashed else "-"
    if len(pts) > 2 or not head:
        xs, ys = zip(*(pts if not head else pts[:-1]))
        ax.plot(xs, ys, color=color, lw=lw, ls=ls, solid_capstyle="butt", zorder=2)
    if head:
        ax.annotate("", xy=pts[-1], xytext=pts[-2], zorder=3,
                    arrowprops=dict(arrowstyle="<|-|>" if both else "-|>", color=color,
                                    lw=lw, ls=ls, shrinkA=0, shrinkB=0, mutation_scale=11))


def tag(ax, x, y, text, size=8, color=INK, ha="center", va="bottom", bold=False):
    ax.text(x, y, text, ha=ha, va=va, fontsize=size, color=color, zorder=4,
            fontweight="bold" if bold else "normal", linespacing=1.2)


# ------------------------------------------------------ fig 1: system block
def fig_system_block():
    fig, ax = canvas(8.8, 9.3)
    left, mid, right = 1, 35, 61           # x của ba cột
    lw_, mw, rw = 24, 16, 26                # bề rộng ba cột
    mid_c = mid + mw / 2

    # Khối nguồn (hàng trên)
    block(ax, 1, 75, 86, 17, "KHỐI NGUỒN", [], AMBER)
    node(ax, 7.5, 80.5, 10, 8, "J4\nNguồn vào", fc="white", ec=AMBER)
    node(ax, 22, 80.5, 14, 8, "D5: SS34\nChắn ngược cực", fc="white", ec=AMBER, size=8)
    node(ax, mid_c, 80.5, 12, 8, "U2: LM7805\nLDO 5 V", fc="white", ec=AMBER)
    arrow(ax, [(12.5, 80.5), (15, 80.5)], AMBER)
    arrow(ax, [(29, 80.5), (37, 80.5)], AMBER)
    tag(ax, 32.5, 81.2, "VCC", color=AMBER, bold=True)
    tag(ax, 32.5, 77.6, "rail động cơ", size=7, color=AMBER)
    # chú giải đặt trong khối nguồn
    ax.plot([58, 63], [83.2, 83.2], color=AMBER, lw=1.6)
    tag(ax, 64.5, 83.2, "đường nguồn", ha="left", va="center", size=8)
    ax.plot([58, 63], [79.7, 79.7], color=NAVY, lw=1.6)
    tag(ax, 64.5, 79.7, "tín hiệu số / dữ liệu", ha="left", va="center", size=8)
    ax.plot([58, 63], [76.9, 76.9], color=NAVY, lw=1.4, ls=(0, (4, 3)))
    tag(ax, 64.5, 76.9, "liên kết cơ khí / cáp J1", ha="left", va="center", size=8)

    # Khối vi điều khiển (trung tâm)
    block(ax, mid, 4, mw, 64, "VI ĐIỀU KHIỂN", [
        "U1: ATmega8L-8P", "DIP-28, 8 MHz", "",
        "Y1: thạch anh", "8 MHz", "",
        "NRST_SW1:", "nút reset", "",
        "J5: cổng nạp ISP",
    ], NAVY, size=8)

    # Công suất & động cơ (trái trên)
    block(ax, left, 40, lw_, 30, "CÔNG SUẤT & ĐỘNG CƠ", [], RED, size=8.5)
    node(ax, 13, 61.5, 20, 6.4, "U4: DRV8872DDA\ncầu H", fc="white", ec=RED, size=8)
    node(ax, 13, 52.5, 20, 4.2, "J1 (M1, M2)", fc="white", ec=RED, size=8)
    node(ax, 13, 44.5, 20, 4.2, "Động cơ DC", fc="white", ec=RED, size=8)
    arrow(ax, [(13, 58.3), (13, 54.6)], RED)
    arrow(ax, [(13, 50.4), (13, 46.6)], RED)
    arrow(ax, [(22.5, 75), (22.5, 70)], AMBER)     # VCC xuống U4
    tag(ax, 24, 72.4, "VCC", color=AMBER, ha="left", va="center", bold=True)
    arrow(ax, [(mid_c, 75), (mid_c, 68)], AMBER)  # +5 V xuống MCU
    tag(ax, mid_c + 1.5, 71.5, "+5 V (rail logic)", color=AMBER, ha="left",
        va="center", bold=True)

    # Encoder (trái giữa)
    block(ax, left, 26, lw_, 12, "PHẢN HỒI ENCODER", [
        "Kênh A, B lấy từ J1", "R7, R8 = 4,7 kΩ kéo lên"], TEAL, size=8)
    arrow(ax, [(13, 40), (13, 38)], NAVY, dashed=True, head=False)
    tag(ax, 14.5, 39, "J1", ha="left", va="center", size=8)

    # Đầu vào & chỉ thị (phải trên)
    block(ax, right, 52, rw, 18, "ĐẦU VÀO & CHỈ THỊ", [
        "3 nút nhấn: PD5, PD6, PD7", "tích cực cao, RN1 1 kΩ", "kéo xuống",
        "LED D2–D4; RV1 10 kΩ"], STEEL, size=8)

    # LCD I2C (phải giữa)
    block(ax, right, 20, rw, 28, "HIỂN THỊ LCD I2C", [], STEEL, size=8)
    node(ax, right + 13, 41, 22, 4.6, "R3, R5 = 4,7 kΩ", fc="white", ec=STEEL, size=8)
    node(ax, right + 13, 34, 22, 5.6, "U3: PCF8574T (0x20)", fc="white", ec=STEEL, size=8)
    node(ax, right + 13, 25.5, 22, 8.4,
         "DS1: WC1602A (4-bit)\nQ1 SS8050: đèn nền\nRV2 10 kΩ: tương phản",
         fc="white", ec=STEEL, size=7.6)
    arrow(ax, [(right + 13, 38.7), (right + 13, 36.8)], STEEL, head=False)
    arrow(ax, [(right + 13, 31.2), (right + 13, 29.7)], STEEL)

    # UART (phải dưới)
    block(ax, right, 4, rw, 12, "GIAO TIẾP UART", [
        "J3: 9600 bps, 8N1"], TEAL, size=8)

    # Tín hiệu giữa các khối (nhãn đặt phía trên đường)
    gx_l, gx_r = (left + lw_ + mid) / 2, (mid + mw + right) / 2
    # công suất <-> MCU
    arrow(ax, [(mid, 65), (left + lw_, 65)], NAVY)
    tag(ax, gx_l, 65.5, "PB1/OC1A", size=7.5)
    arrow(ax, [(mid, 61), (left + lw_, 61)], NAVY)
    tag(ax, gx_l, 61.5, "PB2/OC1B", size=7.5)
    arrow(ax, [(left + lw_, 56), (mid, 56)], NAVY)
    tag(ax, gx_l, 56.5, "~FAULT/PD4", size=7.5)
    # encoder -> MCU
    arrow(ax, [(left + lw_, 33), (mid, 33)], NAVY)
    tag(ax, gx_l, 33.5, "INT0/PD2", size=7.5)
    arrow(ax, [(left + lw_, 28), (mid, 28)], NAVY)
    tag(ax, gx_l, 28.5, "INT1/PD3", size=7.5)
    # nút nhấn, chiết áp -> MCU
    arrow(ax, [(right, 65), (mid + mw, 65)], NAVY)
    tag(ax, gx_r, 65.5, "PD5/6/7", size=7.5)
    arrow(ax, [(right, 58), (mid + mw, 58)], NAVY)
    tag(ax, gx_r, 58.5, "PC0/ADC0", size=7.5)
    # I2C
    arrow(ax, [(mid + mw, 40.5), (right, 40.5)], STEEL, both=True)
    tag(ax, gx_r, 41, "PC4/SDA", size=7.5)
    arrow(ax, [(mid + mw, 34.5), (right, 34.5)], STEEL)
    tag(ax, gx_r, 35, "PC5/SCL", size=7.5)
    # UART
    arrow(ax, [(right, 12.5), (mid + mw, 12.5)], TEAL)
    tag(ax, gx_r, 13, "PD0/RX", size=7.5)
    arrow(ax, [(mid + mw, 7.5), (right, 7.5)], TEAL)
    tag(ax, gx_r, 8, "PD1/TX", size=7.5)

    save(fig, "fig_01_system_block.png")


# ----------------------------------------------------- fig 2: firmware flow
def fig_firmware_flow():
    fig, ax = canvas(8.6, 11.8)
    cx = 38                                  # trục dọc của luồng loop()

    # setup(): hai hàng, mỗi hàng ba bước
    rbox(ax, 1, 91.5, 84, 24.5, "white", NAVY, lw=1.6, z=0)
    tag(ax, 3, 113.6, "setup()", ha="left", va="center", size=10, color=NAVY, bold=True)
    steps = ["Khởi tạo state:\nMODE_POT, log_enabled = 1", "motor_init()", "buttons_init()",
             "lcd_i2c_init()", "uart_init()", "uart_print_help()"]
    xs = [15, 43, 71]
    for i, text in enumerate(steps):
        node(ax, xs[i % 3], 107.5 if i < 3 else 96.5, 22 if i == 0 else 20, 7, text, size=8)
    arrow(ax, [(26, 107.5), (33, 107.5)])
    arrow(ax, [(53, 107.5), (61, 107.5)])
    arrow(ax, [(71, 104), (71, 102), (15, 102), (15, 100)])
    arrow(ax, [(25, 96.5), (33, 96.5)])
    arrow(ax, [(53, 96.5), (61, 96.5)])
    arrow(ax, [(71, 93), (71, 89.5), (cx, 89.5), (cx, 87)])   # vào loop()

    # loop()
    rbox(ax, 1, 1.5, 84, 85.5, "white", STEEL, lw=1.6, z=0)
    tag(ax, 3, 84.5, "loop()", ha="left", va="center", size=10, color=STEEL, bold=True)

    node(ax, cx, 80, 26, 5.2, "now = millis()", size=8.8)
    arrow(ax, [(cx, 77.4), (cx, 73.6)])

    # kiểm tra ~FAULT (hình thoi)
    ax.add_patch(Polygon([(cx, 74.2), (cx + 14, 68.8), (cx, 63.4), (cx - 14, 68.8)],
                         closed=True, fc=SOFT, ec=NAVY, lw=1.3, zorder=2))
    ax.text(cx, 68.8, "~FAULT (PD4)\nở mức thấp?", ha="center", va="center", fontsize=8.5,
            linespacing=1.25, zorder=3)
    node(ax, 71, 68.8, 24, 8.5, "Chốt lỗi: fault = 1,\nmotor_drive(0),\ndừng ngay", fc="#F8E5E5",
         ec=RED, size=8)
    arrow(ax, [(cx + 14, 68.8), (59, 68.8)], RED)
    tag(ax, 52.5, 69.4, "Có", color=RED, size=8, bold=True)
    arrow(ax, [(cx, 63.4), (cx, 58.4)])
    tag(ax, cx + 1.2, 60.6, "Không", ha="left", va="center", size=8, bold=True)

    node(ax, cx, 55.5, 44, 5.8, "buttons_update(&b)\nvà xử lý sự kiện nút", size=8.5)
    arrow(ax, [(71, 64.55), (71, 55.5), (cx + 22, 55.5)], RED)   # nhánh lỗi nhập lại
    arrow(ax, [(cx, 52.6), (cx, 49.6)])
    node(ax, cx, 46.7, 44, 5.8, "uart_poll_cmd(&cmd)\nvà apply_cmd()", size=8.5)

    # bốn nhánh định thời song song
    bx = [11.2, 28.9, 46.6, 64.3]
    labels = [("≥ 200 ms", "motor_rpm_sample()", "cập nhật state.rpm"),
              ("≥ 50 ms", "pot_read_pct() (EMA)\nramp ±2 %", "motor_drive(out)"),
              ("≥ 200 ms", "lcd_i2c_update\n(&state)", "chỉ ghi khi nội dung\nkhác bản cũ"),
              ("≥ 500 ms", "uart_log_state\n(&state)", "nếu log_enabled == 1")]
    bw = 16.8
    arrow(ax, [(cx, 43.8), (cx, 40.8)], head=False)
    ax.plot([bx[0] + bw / 2, bx[3] + bw / 2], [40.8, 40.8], color=NAVY, lw=1.4, zorder=2)
    tag(ax, 62, 46.7, "4 nhánh định thời\nsong song, không chặn", ha="left", va="center",
        size=8, color=NAVY, bold=True)
    for x, (t, a, b) in zip(bx, labels):
        c = x + bw / 2
        arrow(ax, [(c, 40.8), (c, 38.2)])
        node(ax, c, 35.4, bw, 5.0, f"now − t ≥ {t[2:]}?", fc=STEEL, ec=STEEL, color="white",
             size=8, bold=True)
        arrow(ax, [(c, 32.9), (c, 28.1)])
        node(ax, c, 22, bw, 12, f"{a}\n\n{b}", size=7.8)
        arrow(ax, [(c, 16), (c, 11.6)], head=False)
    # gộp nhánh và quay lại đầu vòng lặp
    ax.plot([bx[0] + bw / 2, bx[3] + bw / 2], [11.6, 11.6], color=NAVY, lw=1.4, zorder=2)
    arrow(ax, [(cx, 11.6), (cx, 7.2)])
    node(ax, cx, 5, 44, 4.4, "Quay lại đầu vòng loop()", fc=GRAY, ec=NAVY, size=8.5, bold=True)
    arrow(ax, [(cx - 22, 5), (4.5, 5), (4.5, 80), (cx - 13, 80)], NAVY)

    save(fig, "fig_02_firmware_flow.png")


# ------------------------------------------------------- fig 3: state chart
def fig_mode_state_machine():
    fig, ax = canvas(8.6, 7.6)

    def state(x, y, w, h, title, lines, color):
        block(ax, x, y, w, h, title, lines, color, size=8.3, head=4.2)

    state(2, 50, 31, 20, "MODE_POT", [
        "Trạng thái khởi động",
        "pot_dir = DIR_STOP",
        "Tốc độ theo chiết áp RV1",
        "(EMA, ramp ±2 % / 50 ms)",
        "Chiều chọn bằng nút FWD/BACK"], NAVY)
    state(53, 50, 31, 20, "MODE_BTN", [
        "Ramp ±2 % / 50 ms",
        "Lệnh UART V <n>",
        "hoặc giữ nút FWD/BACK",
        "(−100…+100 %)"], STEEL)
    state(27, 6, 32, 17, "FAULT_LATCHED", [
        "Ngắt động cơ: out = 0",
        "LCD hiển thị D:FLT",
        "Bỏ qua nút FWD/BACK"], RED)

    # điểm khởi động
    ax.add_patch(Circle((5, 74), 1.3, fc=INK, ec=INK, zorder=3))
    arrow(ax, [(5, 72.7), (5, 70)])
    tag(ax, 7.2, 74, "khởi động", ha="left", va="center", size=8)

    # POT <-> BTN
    arrow(ax, [(33, 63), (53, 63)])
    tag(ax, 43, 63.8, "Giữ STOP ≥ 1500 ms\nhoặc UART M\nhoặc UART V <n>", size=7.8)
    arrow(ax, [(53, 54), (33, 54)])
    tag(ax, 43, 54.8, "Giữ STOP ≥ 1500 ms\nhoặc UART M", size=7.8)

    # vào FAULT
    arrow(ax, [(22, 50), (22, 17), (27, 17)], RED)
    tag(ax, 23.5, 34, "~FAULT (PD4)\n= LOW", ha="left", va="center", size=8, color=RED, bold=True)
    arrow(ax, [(64, 50), (64, 17), (59, 17)], RED)
    tag(ax, 62.5, 34, "~FAULT (PD4)\n= LOW", ha="right", va="center", size=8, color=RED, bold=True)

    # ra khỏi FAULT, về chế độ trước đó
    arrow(ax, [(27, 10), (9, 10), (9, 50)], TEAL)
    arrow(ax, [(59, 10), (77, 10), (77, 50)], TEAL)
    tag(ax, 18, 8.8, "~FAULT = HIGH và\nnhấn ngắn STOP\nhoặc UART C", size=7.8, color=TEAL,
        va="top", bold=True)
    tag(ax, 68, 8.8, "~FAULT = HIGH và\nnhấn ngắn STOP\nhoặc UART C", size=7.8, color=TEAL,
        va="top", bold=True)
    tag(ax, 10.5, 34, "về chế độ\ntrước đó", ha="left", va="center", size=7.8, color=TEAL)
    tag(ax, 75.5, 34, "về chế độ\ntrước đó", ha="right", va="center", size=7.8, color=TEAL)

    save(fig, "fig_03_mode_state_machine.png")


# ---------------------------------------------------------- fig 4: memory
def vn(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


def fig_memory_usage():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 4.6))
    fig.subplots_adjust(left=0.1, right=0.97, top=0.82, bottom=0.12, wspace=0.38)
    fig.suptitle("Phân bổ bộ nhớ ATmega8L-8P (firmware PlatformIO, MiniCore)",
                 fontsize=10.5, fontweight="bold", color=NAVY, y=0.97)

    panels = [("Flash (vùng ứng dụng)", 4068, 7680, 8400),
              ("SRAM", 156, 1024, 1120)]
    for ax, (name, used, total, ymax) in zip(axes, panels):
        free = total - used
        ax.bar(0, used, width=0.55, color=STEEL, edgecolor=NAVY, lw=1.1, zorder=3)
        ax.bar(0, free, width=0.55, bottom=used, color=SOFT, edgecolor=NAVY, lw=1.1, zorder=3)
        ax.axhline(total, color=RED, lw=1.2, ls=(0, (5, 3)), zorder=4)
        ax.text(0.34, total + 0.012 * ymax, f"Giới hạn {total} B", color=RED, ha="right", va="bottom",
                fontsize=8, fontweight="bold")

        used_txt = f"Đã dùng\n{used} B ({vn(100 * used / total)} %)"
        free_txt = f"Còn trống\n{free} B ({vn(100 * free / total)} %)"
        small = used < 0.2 * total
        ax.text(0, used / 2 if not small else used + 0.02 * ymax, used_txt, ha="center",
                va="center" if not small else "bottom", fontsize=8.5, fontweight="bold",
                color="white" if not small else NAVY, zorder=5)
        ax.text(0, used + free / 2, free_txt, ha="center", va="center", fontsize=8.5,
                fontweight="bold", color=NAVY, zorder=5)

        ax.set_title(name, fontsize=10, color=INK, pad=8, fontweight="bold")
        ax.set_xlim(-0.5, 0.5)
        ax.set_ylim(0, ymax)
        ax.set_xticks([])
        ax.set_ylabel("Dung lượng (byte)", fontsize=9)
        ax.tick_params(axis="y", labelsize=8.5)
        ax.grid(axis="y", color="#C9D3E3", lw=0.7, zorder=0)
        ax.set_axisbelow(True)
        for side in ("top", "right", "bottom"):
            ax.spines[side].set_visible(False)
        ax.spines["left"].set_color("#7F8FA6")

    save(fig, "fig_04_memory_usage.png")


if __name__ == "__main__":
    fig_system_block()
    fig_firmware_flow()
    fig_mode_state_machine()
    fig_memory_usage()
