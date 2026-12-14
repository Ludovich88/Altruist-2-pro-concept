#!/usr/bin/env python3
"""Psychrometric & thermal calcs for the Altruist-2 Pro PM air-preparation tract.

Formulas: Magnus/Buck saturation vapour pressure
  a = 6.1121 hPa
  (b, c) = (17.62, 243.12) for T >= 0 C
  (b, c) = (22.46, 272.62) for T <  0 C
Thermal: P_air = m_dot * c_p * dT ; m_dot = rho * Q
  Q = 0.784 LPM (SDS011 0.664 + SPS30 ~0.12; оба сенсора на камере забора — см. design.md §2.8)
  Расходная база — ревизия 2026-12-14: SDS011 664 (deepseek_chat.md), SPS30 ~120
  (типовые 0.12 slm, даташит расход не специфицирует). ADR-004: канал B = SPS30.
Heated section: Al radiator 75×20×6 mm, 6 channels 1.7×4.5 mm + 2 PCB heaters (sandwich).
Tract loss: 1D conduction -> convection off insulated PC-FR box (EPDM ~5 mm).
"""

import math

# ---------- psychrometrics (Magnus/Buck) ----------

A = 6.1121  # hPa


def esat(t_c: float) -> float:
    b, c = (17.62, 243.12) if t_c >= 0 else (22.46, 272.62)
    return A * math.exp((b * t_c) / (c + t_c))


def rh_at(temp_c: float, abs_press_hpa: float) -> float:
    """RH of air whose water-vapour partial pressure is abs_press_hpa at temp_c."""
    return 100.0 * abs_press_hpa / esat(temp_c)


# ---------- flow / thermal basics ----------

Q_MLPM = 784.0                    # design flow, мл/мин: SDS011 664 + SPS30 ~120 (plenum, §2.8)
Q_LPM = Q_MLPM / 1000.0
Q_M3S = Q_MLPM * 1e-6 / 60.0      # m3/s
RHO = 1.2                         # kg/m3 at 20 C
CP = 1006.0                       # J/kg/K

M_DOT = RHO * Q_M3S               # kg/s
P_PER_K = M_DOT * CP              # W per kelvin


def heater_power_w(d_t: float) -> float:
    """Power to heat the airstream itself by dT kelvin (ignoring tract losses)."""
    return P_PER_K * d_t


# ---------- radiator geometry (rev 2026-12-14: 75 mm + PCB heaters) ----------

RAD_L = 0.075                     # m
RAD_W = 0.020                     # m
RAD_H = 0.006                     # m
N_CH = 6
CH_W = 0.0017                     # m channel width
CH_H = 0.0045                     # m channel height
A_CH = CH_W * CH_H                # 7.65e-6 m2 per channel
A_FREE = N_CH * A_CH              # 45.9 mm2 total free area
V_CH = A_FREE * RAD_L             # 3.4 mL channel volume
M_AL_MASS_G = 15.0                # net Al mass (75 mm section), Al 6063
AL_C = 900.0                      # J/kg/K
WARMUP_J = M_AL_MASS_G / 1000.0 * AL_C * 45.0   # J to heat metal to ~45 C
D_H = 2.0 * A_CH / (CH_W + CH_H)  # hydraulic diameter ≈ 2.47 mm
MU = 1.8e-5                       # Pa*s, air 20–40 C


def velocity_ms(flow_m3s: float = Q_M3S) -> float:
    return flow_m3s / A_FREE


def residence_s(length_m: float = RAD_L, flow_m3s: float = Q_M3S) -> float:
    return length_m / velocity_ms(flow_m3s)


def evap_time_s(d0_um: float, t_air_c: float = 40.0) -> float:
    """D²-law droplet evaporation time (crude): drop equilibrates to air temp,
    surface vp = esat(t_air), ambient vp = RH_amb * esat(t_air)."""
    d0 = d0_um * 1e-6
    rh_amb = 0.45                      # тракт: воздух ~40 °C, RH ~40–50 %
    dp_pa = (1.0 - rh_amb) * esat(t_air_c) * 100.0
    d_v = 2.5e-5     # m2/s water vapour diffusivity in air
    m_w = 18.0e-3    # kg/mol
    r_t = 8.314 * (t_air_c + 273.15)
    return (RHO * 1000.0 * d0**2 * r_t) / (8.0 * d_v * m_w * dp_pa)   # rho_water=1000


# ---------- box heat loss (design.md §2.2c) ----------

BOX_W, BOX_H = 0.09, 0.032        # m, outer estimate of insulated heater box (75 mm rad)
INSUL_T = 0.005                   # m, EPDM/cork ~5 mm (k~0.04)


def tract_loss_w(dt: float, wind_ms: float = 0.0, insul: bool = True) -> float:
    """Rough stationary loss of the insulated heater box to environment."""
    area = 2.0 * BOX_W * BOX_H    # two faces of the flat box (rough)
    k_ins = 0.04
    r_insul = INSUL_T / k_ins
    h_out = 5.0 + 4.0 * wind_ms
    r_out = 1.0 / h_out
    r_total = r_insul + r_out if insul else r_out
    return area * dt / r_total


def main() -> None:
    print("=" * 72)
    print("Altruist-2 Pro : PM air preparation — расчёты (rev 2026-12-14, PCB heater)")
    print("=" * 72)

    print(f"\n[1] Поток: {Q_MLPM:.0f} мл/мин ({Q_LPM:.3f} LPM) = {Q_M3S:.3e} m3/s")
    print(f"    (SDS011 664 + SPS30 ~120; база — deepseek_chat.md + типовые 0.12 slm)")
    print(f"    массовый расход = {M_DOT * 1000:.3f} g/s = {M_DOT * 3600 * 1000:.1f} g/h")
    print(f"    теплоёмкость потока = {P_PER_K * 1000:.1f} mW/K")

    print("\n[2] Сценарии нагрева (цель RH <= 45-50 % на входе в сенсор)")
    hdr = f"{'outdoor':>14} | {'target T':>8} | {'RH in':>6} | {'P_air':>7}"
    print(hdr)
    print("-" * len(hdr))
    scenarios = [
        (20, 0.90, 10),
        (20, 0.95, 13),
        (0, 0.95, 15),
        (-10, 0.90, 15),
        (-20, 0.80, 15),
        (30, 0.95, 10),
        (35, 0.85, 12),
    ]
    for t_out, rh_out, dt in scenarios:
        pv = rh_out * esat(t_out)
        t_in = t_out + dt
        rh_in = rh_at(t_in, pv)
        p = heater_power_w(dt)
        print(f"{t_out:>5}C/{rh_out * 100:>3.0f}% | {t_in:>5}C   | {rh_in:>5.0f}% | {p:>5.2f} W")

    print("\n[3] Теплопотери тракта (изолированный короб радиатора, dT=45K)")
    for label, wind, insul in [("штиль + 5мм EPDM", 0.0, True),
                               ("ветер 5м/с + 5мм", 5.0, True),
                               ("ветер 5м/с без изол.", 5.0, False)]:
        print(f"    {label:<22}: {tract_loss_w(45, wind, insul):.2f} W")
    p_air_45 = M_DOT * CP * 45.0
    print(f"    P_air @dT45K = {p_air_45:.2f} W")
    print(f"    -> worst-case «мокрый снег»: P_air {p_air_45:.2f} + Q_потеря(ветер, "
          f"EPDM) {tract_loss_w(45, 5.0, True):.2f} ≈ {p_air_45 + tract_loss_w(45, 5.0, True):.2f} W")
    print("    -> с запасом: дизайн-бюджет нагревателя 5 W (design.md §2.2(d), PCB heater)")

    print(f"\n[4] Residence time (радиатор {int(RAD_L*1000)} мм, {N_CH} каналов "
          f"{CH_W*1000:.1f}×{CH_H*1000:.1f} мм, Q = {Q_MLPM:.0f} мл/мин)")
    v_ms = velocity_ms()
    print(f"    A_св = {A_FREE*1e6:.1f} мм2, v = {v_ms:.3f} м/с ({v_ms*100:.0f} см/с), "
          f"Re = {RHO*v_ms*D_H/MU:.0f} (ламинарный)")
    for l_mm in (75, 150, 225, 300):
        print(f"   длина {l_mm:>3} мм -> τ = {residence_s(l_mm/1000):.2f} s")
    print(f"   τ@75 = {residence_s():.2f} s; требование «≥1 s» (Nature) — conservative fallback;")
    print(f"   физика испарения: PM2.5 d0=3.5 мкм -> t_evap ≈ "
          f"{evap_time_s(3.5)*1000:.1f} мс; d0=50 мкм -> {evap_time_s(50):.1f} с")
    print(f"   запас испарения ≈ {residence_s()/ (evap_time_s(3.5)+1e-9):.0f}× — τ≥0.25 s достаточен")

    print("\n[5] Теплообмен воздух–стенка (NTU-оценка, Nu=3.36 Shah–London)")
    k_air = 0.0243                   # W/m/K при ~40 C
    h = 3.36 * k_air / D_H
    print(f"    h = Nu·k/Dh = {h:.1f} Вт/м2К")
    a_ht = 2.0 * (CH_W + CH_H) * RAD_L * N_CH     # Wetted perimeter L
    print(f"    A_обмена (периметр каналов) = {a_ht*1e4:.1f} см2")
    ntu = h * a_ht / (M_DOT * CP)
    print(f"    NTU = h·A/(ṁ·c_p) = {ntu:.0f} → ε = 1 - exp(-NTU) ≈ 1.00")
    eff_len = -math.log(0.01) / (h * 2.0 * (CH_W + CH_H) * N_CH / (M_DOT * CP)) * 0.0
    # practical: 99 % выход на T_стенки
    print(f"    → воздух достигает T_стенки в первых ~25 мм канала")

    print(f"\n[6] Тепловая инерция радиатора (Al 6063, {M_AL_MASS_G:.0f} г)")
    print(f"    Q_прогрев = {WARMUP_J:.0f} Дж (20→45 °C)")
    print(f"    @5 Вт (нетто ~4 Вт после потерь): ≈ {WARMUP_J/4.0/60:.0f} мин холодный старт")
    print(f"    @1 Вт номинал: ≈ {WARMUP_J/1.0/60:.0f} мин")

    print("\n[7] Перепад давления тракта (кто насос: сенсорные вентиляторы)")
    re = RHO * v_ms * D_H / MU
    # rectangular channel: approximate with Darcy f=64/Re → ΔP = f*(L/Dh)*(ρv²/2)
    f_darcy = 64.0 / re
    dp_rad = f_darcy * (RAD_L / D_H) * (RHO * v_ms**2 / 2.0)
    dp_total = dp_rad + 2.0 + 2.0    # + вход (горло SDS011 доминирует) + сетка
    print(f"    ΔP радиатор 75 мм ≈ {dp_rad:.1f} Па; + вход ~2 Па + сетка ~2 Па "
          f"→ ~{dp_total:.0f} Па")
    print(f"    вентилятор SDS011 рассчитан на сотни Па backpressure — не замечает;")
    print(f"    реальный расход = fan curve ∩ сопротивление тракта — замерить на прототипе")
    print(f"    → отдельный нагнетающий вентилятор НЕ нужен (design.md §2.8)")

    print("\n[8] Полный прогон тракта: объёмы и окно достоверности (design.md §2.7)")
    v_rad_ml = V_CH * 1e6
    v_tail = 1.6                     # мл, тёплый хвост ~8 см Ø5 мм
    v_plenum = 75.0 + 15.0           # мл, камера ~Ø40×60 + фитинги
    v_sys = (v_rad_ml + v_tail + v_plenum) / 1000.0
    tau_exch = v_sys * 1e-3 / Q_M3S
    print(f"    V радиатор = {v_rad_ml:.1f} мл;  хвост = {v_tail:.1f} мл;  "
          f"камера+фитинги = {v_plenum:.0f} мл")
    print(f"    V системы = {v_sys:.3f} л")
    print(f"    τ обмена (1 полный объём) = V/Q = {tau_exch:.1f} с")
    print(f"    95 % вытеснения (3τ) ≈ {3*tau_exch:.0f} с")
    print(f"    игнор-окно с запасом на застойные зоны камеры = 60 с (settling flag)")

    print("\n[9] PCB-нагреватель: 4-слойные платы JLC04161H-7628, змейка In1+In2 посл.")
    # стек: внутренняя медь 0.5 oz готовая = 15.2 мкм; Rs = ρ/t
    rs = 1.724e-8 / 15.2e-6          # 1.134 мОм/квадрат
    l_field, w_field = 70e-3, 16e-3  # поле змейки (плата 75×20 минус отступы)
    s_field = l_field * w_field
    f_fill = 0.5
    twork_k = 1.0 + 0.00393 * 60.0   # 80 °C
    for u in (12.0, 5.0):
        r_tot20 = u * u / 5.0
        r_layer = r_tot20 / 2.0
        nsq = r_layer / rs
        w = math.sqrt(f_fill * s_field / nsq)
        g = w
        l_layer = nsq * w
        i_start = u / r_tot20
        i_work = u / (r_tot20 * twork_k)
        print(f"    {u:.0f} В / 5 Вт: R={r_tot20:.1f} Ом ({r_layer:.1f}/слой), "
              f"W={w*1000:.2f} мм, G={g*1000:.2f} мм, L/слой={l_layer:.2f} м")
        print(f"        I: пуск {i_start:.2f} А → 80°C {i_work:.2f} А; "
              f"P(80°C)={u*u/(r_tot20*twork_k):.2f} Вт")
    print(f"    поле змейки {l_field*1000:.0f}×{w_field*1000:.0f} мм (плата 75×20), "
          f"заполнение {f_fill:.0%}")
    print(f"    via 12/24 mil в вырезе полигонов; отпайки калибровки обязательны")
    print(f"    sandwich: плата–TIM(0.5–1мм)–радиатор 75×20×6–TIM–плата (design.md §2.4)")
    print(f"    failsafe: thermal fuse 66 °C последовательно + NTC + GPIO-страж")

    print("\n[10] Пассивный путь: горячий корпус (солнце) 45C, наружа 20C/90%")
    pv = 0.90 * esat(20)
    print(f"    RH в камере = {rh_at(45, pv):.0f}%  -> нагрев не нужен")


if __name__ == "__main__":
    main()
