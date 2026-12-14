# 02 — PM-сенсоры (двойная верификация)

**Решение:** [ADR-004](../decisions/ADR-004-pm-pair-sds011-sps30.md) —
**SDS011 (канал A) + SPS30 (канал B)**, два разных производителя: расхождение
показаний = индикатор достоверности.

| | SDS011 (A) | SPS30 (B) |
|---|---|---|
| Производитель | NovaFitness | Sensirion |
| Принцип | лазер + вентилятор | лазер + sheath air + auto-clean |
| Точность | ±15 % / ±10 µg | ±(5 µg + 5 %), **MCERTS** (2020) |
| Дрейф/ресурс | лазер ~8000 ч | ≤1.25 µg/год, MTTF >10 лет |
| Фракции | PM2.5, PM10 | PM1/2.5/4/10 + 5 бинов числ. конц. |
| Интерфейс | UART 9600 8N1 | UART (SHDLC 115200) или I²C |
| Питание | 5 В, ~90 мА, >1 Вт | 5 В, ~55 мА ср. |
| Условия | −10…+50 °C, **RH ≤70 %** | −10…+60 °C |
| Цена | €24 (Tinytronics) | $40–50 (DigiKey/Mouser) |

## Обвязка

1. **Питание**: SDS011 — отдельный DC-DC (пусковой ток вентилятора, ripple <20 мВ,
   470 µF у разъёма); SPS30 — свой LDO 5 В.
2. **UART**: 2 аппаратных порта (SDS011 9600 8N1; SPS30 SHDLC 115200), TVS на кабельных
   линиях.
3. **Механика/воздух**: разнос впусков >10 см, виброразвязка вентилятора SDS011
   (резиновые стойки), вертикальная ориентация по datasheet.
4. **Конденсат**: подогрев входа по RH (узел 11, ADR-002) — RH >70 % убивает камеру SDS011.
5. **Обслуживание**: SDS011 — duty-cycling 30 с/мин (×2 ресурс лазера) + сервис ~12 мес;
   SPS30 — периодическая автоочистка (fan/сonomous по SHDLC).

## Ссылки

- SDS011 datasheet (локальный): [datasheets/SDS011_datasheet_V1.3.pdf](datasheets/SDS011_datasheet_V1.3.pdf)
- SPS30 datasheet (Sensirion): https://sensirion.com/products/catalog/SPS30/
- SPS30 MCERTS-сертификат: https://sensirion.com/media/documents/CA1FDE3B/69E22684/SE_Bro_Particulate_Matter-SEN-web_250923.pdf
- Полевые данные SDS011 (VAQUUMS): https://vaquums.eu/sensor-db/sensors/nova-fitness-sds011
- Intercomparison SPS30 vs PMS5003 (Heliyon 2023): https://pmc.ncbi.nlm.nih.gov/articles/PMC10176080/

## Отклонённые варианты (см. ADR-004)

PMSA003, PMS5003, SEN55, SEN65, 2× SPS30 — даташиты удалены; обоснование в ADR-004,
git-история trade-study.
