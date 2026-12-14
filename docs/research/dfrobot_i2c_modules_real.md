# DFRobot: модули с реальным интерфейсом I2C

> Отфильтровано из [`dfrobot_i2c_modules.md`](dfrobot_i2c_modules.md) (341 позиция с тегом «I2C»):
> исключены платы, шилды и комплекты (DFRduino, FireBeetle, micro:bit, ESP32 и т.п.),
> WS2812/LED-матрицы и светодиодные модули, ИК-пульты, моторы, насосы, кабели, датчик веса на HX711 (не I2C),
> аналоговые 4–20 мА версии и прочие ошибочно помеченные позиции.

> **Итог: 138 позиций, реально использующих шину I2C.** Из них снятых с производства: 11 (помечены †).
> Дата: 15.10.2026 · Источник: официальный API dfrobot.com (категория «Sensors», тег интерфейса I2C + ручная вычитка).

## Экология / метео (температура, влажность, давление) (33)

| SKU | Модель / название | Цена, USD | Доп. интерфейсы | Описание (RU) |
|---|---|---|---|---|
| DFR0558 | [Gravity: I2C High Temperature Sensor (K-Type, 800℃)](https://www.dfrobot.com/product-1753.html) | 24.90 | — | измеритель высоких температур по термопаре K-типа (до 800°C) |
| SEN0140 | [Fermion: 10 DOF IMU Sensor - ADXL345+ITG3205+VCM5883L+BMP280 (Breakout)](https://www.dfrobot.com/product-818.html) | 12.90 | — | 10-DOF IMU: ADXL345 (акс.) + ITG3205 (гиро) + VCM5883L (магн.) + BMP280 (давление) |
| SEN0206 | [Gravity: I2C Non-contact IR Temperature Sensor For Arduino (MLX90614-DCC)](https://www.dfrobot.com/product-1495.html) | 18.50 | — | бесконтактный ИК-термометр (Melexis MLX90614) |
| SEN0227 | [SHT20 I2C Temperature & Humidity Sensor (Waterproof Probe)](https://www.dfrobot.com/product-1636.html) | 22.50 | — | цифровой термогигрометр (Sensirion SHT20), водозащищённый зонд |
| SEN0236 | [Gravity: I2C BME280 Environmental Sensor](https://www.dfrobot.com/product-1606.html) | 15.00 | — | 3-в-1 сенсор среды: влажность, давление, температура (Bosch BME280) |
| SEN0248 | [Gravity: I2C BME680 Environmental Sensor](https://www.dfrobot.com/product-1697.html) | 18.90 | — | 4-в-1 сенсор среды: VOC, влажность, давление, температура (Bosch BME680) |
| SEN0251 | [Gravity: BMP388 Barometric Pressure Sensors](https://www.dfrobot.com/product-1792.html) | 6.90 | — | датчик давления + температуры (Bosch BMP388) |
| SEN0252 | [Gravity: BMX160+BMP388 10 DOF Sensor (Discontinued) †](https://www.dfrobot.com/product-1928.html) | 0.00 | — | 10-DOF: IMU BMX160 (акс.+гиро+магн.) + барометр BMP388 (снят с производства) |
| SEN0253 | [Gravity: 10 DOF IMU AHRS BNO055 + BMP280](https://www.dfrobot.com/product-1793.html) | 25.90 | — | 10-DOF AHRS: BNO055 (9-осевой IMU) + барометр BMP280, сплавление на борту |
| SEN0263 | [Gravity: I2C Non-contact IR Temperature Sensor (MLX90614-DCI)](https://www.dfrobot.com/product-1745.html) | 59.00 | — | бесконтактный ИК-термометр (Melexis MLX90614) |
| SEN0330 | [Fermion: SHT30 Digital Temperature & Humidity Sensor (Breakout)](https://www.dfrobot.com/product-2012.html) | 6.90 | — | цифровой термогигрометр (Sensirion SHT30/31/35) |
| SEN0331 | [Fermion: SHT31 Digital Temperature & Humidity Sensor (Breakout, I2C)](https://www.dfrobot.com/product-2013.html) | 8.90 | — | цифровой термогигрометр (Sensirion SHT30/31/35) |
| SEN0332 | [Fermion: SHT31-F Digital Temperature & Humidity Sensor (Breakout, I2C)](https://www.dfrobot.com/product-2015.html) | 9.70 | — | цифровой термогигрометр (Sensirion SHT30/31/35) |
| SEN0333 | [Fermion: SHT35 Digital Temperature & Humidity Sensor (Breakout)](https://www.dfrobot.com/product-2016.html) | 16.90 | — | цифровой термогигрометр (Sensirion SHT30/31/35) |
| SEN0334 | [Gravity: SHT31-F Digital Temperature and Humidity Sensor](https://www.dfrobot.com/product-2014.html) | 9.90 | — | цифровой термогигрометр (Sensirion SHT30/31/35) |
| SEN0343 | [Fermion: LWLP5000 Differential Pressure Sensor - ±500pa (Breakout)](https://www.dfrobot.com/product-2096.html) | 39.90 | — | сенсор дифференциального давления ±500 Па |
| SEN0371 | [Fermion: BMP388 Digital Pressure Sensor (Breakout, I2C/SPI)](https://www.dfrobot.com/product-2139.html) | 9.90 | — | датчик давления + температуры (Bosch BMP388) |
| SEN0372 | [Fermion: BMP280 Digital Pressure Sensor (Breakout)](https://www.dfrobot.com/product-2140.html) | 5.90 | — | датчик давления + температуры (Bosch BMP280) |
| SEN0375 | [Fermion: BME680 Environmental Sensor (Breakout)](https://www.dfrobot.com/product-2143.html) | 17.90 | — | 4-в-1 сенсор среды: VOC, влажность, давление, температура (Bosch BME680) |
| SEN0385 | [SHT31 Outdoor Temperature & Humidity Sensor (-40℃~125℃) - I2C](https://www.dfrobot.com/product-2160.html) | 19.90 | — | цифровой термогигрометр (Sensirion SHT30/31/35) |
| SEN0414 | [Fermion: SHTC3 Temperature & Humidity Sensor (Breakout)](https://www.dfrobot.com/product-2436.html) | 4.90 | — | цифровой термогигрометр (Sensirion SHTC3) |
| SEN0423 | [Fermion: BMP390L Digital Barometric Pressure Sensor (Breakout, I2C/SPI)](https://www.dfrobot.com/product-2432.html) | 10.90 | SPI | датчик давления + температуры (Bosch BMP390) |
| SEN0428 | [Fermion: SHT40 Temperature & Humidity Sensor (Breakout)](https://www.dfrobot.com/product-2437.html) | 7.50 | — | цифровой термогигрометр (Sensirion SHT40) |
| SEN0434 | [Fermion: STS35 High Accuracy Digital Temperature Sensor (Breakout)](https://www.dfrobot.com/product-2548.html) | 7.50 | — | высокоточный цифровой термометр (Sensirion STS35) |
| SEN0435 | [Fermion: MCP9808 High Accuracy Temperature Sensor (Breakout, I2C)](https://www.dfrobot.com/product-2546.html) | 6.90 | — | высокоточный цифровой термометр (Microchip MCP9808) |
| SEN0456 | [Gravity: Air Pressure Sensor (15-700kPa) - I2C - MPX5700AP](https://www.dfrobot.com/product-2490.html) | 54.90 | — | сенсор абсолютного давления 15–700 кПа (NXP MPX5700AP) |
| SEN0497 | [Gravity: DHT20 Temperature & Humidity Sensor for Arduino](https://www.dfrobot.com/product-2391.html) | 7.90 | — | цифровой термогигрометр (ASAIR DHT20) |
| SEN0500 | [Fermion: Temperature & Humidity(SHTC3), Pressure(BMP280), Ambient Light(VEML7700) and UV(ML8511) Sensor(Breakout)](https://www.dfrobot.com/product-2522.html) | 24.90 | UART | мультисенсор Fermion 5-в-1: SHTC3 + BMP280 + VEML7700 + ML8511 |
| SEN0501 | [Gravity: High Accuracy Temperature, Humidity, Pressure, Ambient Light and UV Sensor - I2C/UART](https://www.dfrobot.com/product-2528.html) | 29.90 | UART | мультисенсор 5-в-1: температура, влажность, давление, освещённость, УФ |
| SEN0516 | [Fermion: ICP-10111 Pressure Sensor (Breakout, I2C)](https://www.dfrobot.com/product-2524.html) | 7.90 | — | сверхточный барометр (TDK ICP-10111) |
| SEN0517 | [Gravity: ICP-10111 Pressure Sensor](https://www.dfrobot.com/product-2525.html) | 9.90 | — | сверхточный барометр (TDK ICP-10111) |
| SEN0527 | [Fermion: AHT20 Temperature and Humidity Sensor (Breakout)](https://www.dfrobot.com/product-2603.html) | 3.50 | — | цифровой термогигрометр (ASAIR AHT20) |
| SEN0528 | [Gravity: AHT20 Temperature and Humidity Sensor](https://www.dfrobot.com/product-2604.html) | 3.90 | — | цифровой термогигрометр (ASAIR AHT20) |
| SEN0546 | [I2C Temperature & Humidity Sensor (Stainless Steel Shell)](https://www.dfrobot.com/product-2600.html) | 6.90 | — | цифровой термогигрометр в нержавеющем корпусе |

## Газоанализ и качество воздуха (27)

| SKU | Модель / название | Цена, USD | Доп. интерфейсы | Описание (RU) |
|---|---|---|---|---|
| SEN0318 | [Gravity: CCS811 Air Quality Sensor (Discontinued) †](https://www.dfrobot.com/product-1981.html) | 0.00 | — | датчик качества воздуха eCO₂/TVOC (AMS CCS811) |
| SEN0321 | [Gravity: Electrochemical Ozone / O3 Sensor (0-10 ppm, I2C)](https://www.dfrobot.com/product-2005.html) | 49.00 | — | электрохимический сенсор озона O₃ |
| SEN0322 | [Gravity: Electrochemical Oxygen / O2 Air Monitoring Sensor (0-25%Vol, I2C)](https://www.dfrobot.com/product-2052.html) | 53.90 | — | электрохимический кислородный сенсор 0–25% (калиброванный) |
| SEN0335 | [Fermion: ENS160+BME280 Environmental Sensor - TVOC, eCO2, Temp & Humidity (Breakout)](https://www.dfrobot.com/product-2064.html) | 29.90 | — | датчик качества воздуха TVOC/eCO₂/AQI (ScioSense ENS160) |
| SEN0339 | [Fermion: CCS811 Air Quality Sensor (Breakout) (Discontinued) †](https://www.dfrobot.com/product-2065.html) | 0.00 | — | датчик качества воздуха eCO₂/TVOC (AMS CCS811) |
| SEN0376 | [Gravity: Factory Calibrated Electrochemical Alcohol Sensor (0-5ppm, I2C&UART)](https://www.dfrobot.com/product-2186.html) | 29.50 | UART | электрохимический сенсор паров алкоголя |
| SEN0377 | [Gravity: MEMS Gas Sensor (CO, Alcohol, NO2 & NH3) - I2C - MiCS-4514](https://www.dfrobot.com/product-2417.html) | 39.90 | — | мультиметаллический газовый сенсор CO/спирт/NO₂/NH₃ (MiCS-4514) |
| SEN0392 | [Fermion: SGP40 VOC Air Quality Sensor - Smart IAQ Monitoring (Breakout)](https://www.dfrobot.com/product-2241.html) | 14.50 | — | сенсор летучих органических соединений VOC (Sensirion SGP40) |
| SEN0394 | [Gravity: SGP40 Air Quality Sensor](https://www.dfrobot.com/product-2251.html) | 13.90 | — | сенсор летучих органических соединений VOC (Sensirion SGP40) |
| SEN0460 | [Gravity: PM2.5 Air Quality Sensor](https://www.dfrobot.com/product-2439.html) | 39.90 | — | оптический счётчик пыли PM2.5 (Plantower PMSA003) |
| SEN0465 | [Gravity: Factory Calibrated Electrochemical Oxygen / O2 Sensor (0-25%Vol, I2C & UART)](https://www.dfrobot.com/product-2510.html) | 84.90 | Analog, UART | электрохимический кислородный сенсор 0–25% (калиброванный) |
| SEN0466 | [Gravity: Factory Calibrated Electrochemical CO Sensor (0-1000 ppm, I2C & UART)](https://www.dfrobot.com/product-2508.html) | 66.90 | Analog, UART | электрохимический CO-сенсор (калиброванный) |
| SEN0467 | [Gravity: H2S Sensor (Calibrated) - I2C & UART](https://www.dfrobot.com/product-2511.html) | 72.90 | Analog, UART | электрохимический сенсор сероводорода H₂S |
| SEN0468 | [Gravity: CL2 Sensor (Calibrated) - I2C & UART](https://www.dfrobot.com/product-2512.html) | 136.90 | Analog, UART | электрохимический сенсор хлора Cl₂ |
| SEN0469 | [Gravity: NH3 Sensor (Calibrated) - I2C & UART](https://www.dfrobot.com/product-2513.html) | 136.90 | Analog, UART | электрохимический сенсор аммиака NH₃ |
| SEN0470 | [Gravity: Factory Calibrated Electrochemical SO2 Sensor (0-20ppm, I2C&UART)](https://www.dfrobot.com/product-2514.html) | 152.90 | Analog, UART | электрохимический сенсор диоксида серы SO₂ |
| SEN0471 | [Gravity: Factory Calibrated Electrochemical Nitrogen Dioxide Sensor (0-20ppm, I2C/UART)](https://www.dfrobot.com/product-2515.html) | 152.90 | Analog, UART | электрохимический сенсор NO₂ |
| SEN0472 | [Gravity: Factory Calibrated Electrochemical Ozone Sensor (0-10 ppm, I2C & UART)](https://www.dfrobot.com/product-2516.html) | 152.90 | Analog, UART | электрохимический сенсор озона O₃ |
| SEN0473 | [Gravity: Factory Calibrated Electrochemical Hydrogen Sensor (0-1000ppm, I2C&UART)](https://www.dfrobot.com/product-2517.html) | 167.90 | Analog, UART | электрохимический сенсор водорода H₂ |
| SEN0474 | [Gravity: HCL Sensor (Calibrated, I2C & UART, 0-10ppm)](https://www.dfrobot.com/product-2518.html) | 167.90 | Analog, UART | электрохимический сенсор хлороводорода HCl |
| SEN0475 | [Gravity: HF Sensor (Calibrated) - I2C & UART](https://www.dfrobot.com/product-2519.html) | 248.90 | Analog, UART | электрохимический сенсор фтороводорода HF |
| SEN0476 | [Gravity: PH3 Phosphine Gas Sensor (Calibrated, I2C & UART, 0-1000ppm)](https://www.dfrobot.com/product-2520.html) | 248.90 | Analog, UART | электрохимический сенсор фосфина PH₃ |
| SEN0496 | [Gravity: Electrochemical Oxygen / O2 Sensor (0-100%Vol, I2C)](https://www.dfrobot.com/product-2569.html) | 95.90 | — | электрохимический кислородный сенсор 0–100% (калиброванный) |
| SEN0514 | [Gravity: ENS160 Air Quality Sensor](https://www.dfrobot.com/product-2526.html) | 19.90 | — | датчик качества воздуха TVOC/eCO₂/AQI (ScioSense ENS160) |
| SEN0515 | [Fermion: ENS160 Smart Air Quality Sensor - TVOC/eCO2/AQI Monitor (Breakout)](https://www.dfrobot.com/product-2523.html) | 14.90 | SPI | датчик качества воздуха TVOC/eCO₂/AQI (ScioSense ENS160) |
| SEN0536 | [Gravity: I2C SCD41 Infrared Carbon Dioxide / CO2 Sensor (400 - 5000 ppm)](https://www.dfrobot.com/product-2646.html) | 44.90 | — | CO₂-сенсор NDIR (Sensirion SCD41), 400–5000 ppm |
| SEN0537 | [Indoor ENS160 Air Quality Sensor - I2C](https://www.dfrobot.com/product-2623.html) | 29.90 | — | датчик качества воздуха TVOC/eCO₂/AQI (ScioSense ENS160) |

## Свет, цвет и УФ (9)

| SKU | Модель / название | Цена, USD | Доп. интерфейсы | Описание (RU) |
|---|---|---|---|---|
| SEN0097 | [Fermion: BH1750 Light Sensor (Breakout)](https://www.dfrobot.com/product-531.html) | 4.50 | — | сенсор освещённости (Rohm BH1750) |
| SEN0212 | [Gravity: TCS34725 RGB Color Sensor for Arduino](https://www.dfrobot.com/product-1546.html) | 7.90 | — | RGB-датчик цвета (AMS TCS34725) |
| SEN0228 | [Gravity: I2C VEML7700 Ambient Light Sensor (0~120Klx)](https://www.dfrobot.com/product-1620.html) | 9.90 | — | сенсор освещённости 0–120 клюкс (Vishay VEML7700) |
| SEN0303 | [Gravity: VEML6075 UV Sensor Module (315~375nm) (Discontinued) †](https://www.dfrobot.com/product-1906.html) | 0.00 | — | УФ-сенсор UVA/UVB (Vishay VEML6075) |
| SEN0364 | [Gravity: AS7341 11-Channel Visible Light Sensor](https://www.dfrobot.com/product-2131.html) | 17.50 | — | 11-канальный спектральный сенсор видимого света (AMS AS7341) |
| SEN0365 | [Fermion: AS7341 11-Channel Visible Light Sensor (Breakout)](https://www.dfrobot.com/product-2132.html) | 16.50 | — | 11-канальный спектральный сенсор видимого света (AMS AS7341) |
| SEN0390 | [Ambient Light Sensor (0-200klx)](https://www.dfrobot.com/product-2183.html) | 8.90 | — | сенсор освещённости 0–200 клюкс (LTR-303ALS или аналог) |
| SEN0403 | [Fermion: TCS3430 Tristimulus Color Sensor (Breakout)](https://www.dfrobot.com/product-2257.html) | 14.90 | — | трихроматический датчик цвета (AMS TCS3430) |
| SEN0404 | [Gravity: TCS3430 Tristimulus Color Sensor](https://www.dfrobot.com/product-2303.html) | 17.50 | — | трихроматический датчик цвета (AMS TCS3430) |

## Дальномеры и лидары (15)

| SKU | Модель / название | Цена, USD | Доп. интерфейсы | Описание (RU) |
|---|---|---|---|---|
| SEN0005 | [SRF02 Ultrasonic Distance Sensor (16-600cm, I2C/TTL)](https://www.dfrobot.com/product-325.html) | 18.50 | UART | ультразвуковой дальномер 16–600 см (Devantech SRF02) |
| SEN0007 | [SRF08 Ultrasonic Distance Sensor (3-600cm, I2C) (Discontinued) †](https://www.dfrobot.com/product-141.html) | 0.00 | — | ультразвуковой дальномер 3–600 см (Devantech SRF08) |
| SEN0008 | [SRF10 Ultrasonic Range Finder Module (3-600cm, I2C)](https://www.dfrobot.com/product-362.html) | 45.00 | — | ультразвуковой дальномер 3–600 см (Devantech SRF10) |
| SEN0238 | [TF02-Pro ToF Single-Point Ranging Solid State LiDAR Sensor (40m, UART / I2C, IP65) †](https://www.dfrobot.com/product-1599.html) | 87.90 | UART | одноточечный лазерный лидар 40 м (Benewake TF02-Pro) |
| SEN0245 | [Gravity: VL53L0X ToF Distance Sensor (30-2000mm)](https://www.dfrobot.com/product-1706.html) | 12.90 | — | лазерная ToF-дальномерка до 2 м (ST VL53L0X) |
| SEN0304 | [Gravity: URM09 Ultrasonic Distance Sensor (2～500cm, I2C)](https://www.dfrobot.com/product-1832.html) | 12.90 | — | ультразвуковой дальномер 2–500 см |
| SEN0340 | [TF-Luna ToF Single-Point Ranging Solid State LiDAR Sensor (8m, UART / I2C) †](https://www.dfrobot.com/product-1995.html) | 24.90 | UART | миниатюрный лазерный лидар 8 м (Benewake TF-Luna) |
| SEN0352 | [Fermion: URM13 High Sensitivity Ultrasonic Distance Sensor (Breakout, 15-900cm, I2C / UART / PULSE)](https://www.dfrobot.com/product-2161.html) | 24.00 | RS485, UART | чувствительный ультразвуковой дальномер 15–900 см |
| SEN0378 | [Fermion: VL53L3CX ToF Distance Ranging Sensor (25-3000mm) (Breakout)](https://www.dfrobot.com/product-2256.html) | 8.90 | — | многоточечный ToF-дальномер 25–3000 мм (ST VL53L3CX) |
| SEN0413 | [TOF IR Distance Sensor (0.2~12m) (Discontinued) †](https://www.dfrobot.com/product-2281.html) | 0.00 | — | инфракрасный ToF-дальномер 0.2–12 м |
| SEN0427 | [Fermion: VL6180X ToF Distance Ranging Sensor (5-100mm) (Breakout)](https://www.dfrobot.com/product-2287.html) | 9.50 | — | лазерная ToF-дальномерка 5–100 мм (ST VL6180X) |
| SEN0429 | [Fermion: TMF8701 ToF Distance Ranging Sensor (10-60cm) (Breakout)](https://www.dfrobot.com/product-2462.html) | 13.00 | — | мультиточечный ToF-сенсор 10–60 см (AMS TMF8701) |
| SEN0430 | [Fermion: TMF8801 ToF Distance Ranging Sensor (20-2500mm) (Breakout, I2C)](https://www.dfrobot.com/product-2438.html) | 13.00 | — | ToF-дальномер 20–2500 мм (AMS TMF8801) |
| SEN0524 | [ToF Laser Ranging Module for Outdoor (15m, Discontinued) †](https://www.dfrobot.com/product-2536.html) | 0.00 | UART | лазерный ToF-модуль до 15 м |
| SEN0585 | [XT-S1 ToF Single-Point Ranging LiDAR Sensor (0.3-30m)](https://www.dfrobot.com/product-2770.html) | 55.00 | Digital, UART | одноточечный ToF-лидар 0.3–30 м |

## Инерциальные и магнитные (IMU, компасы) (17)

| SKU | Модель / название | Цена, USD | Доп. интерфейсы | Описание (RU) |
|---|---|---|---|---|
| DFR1179 | [ZL9NSQ 3D Wireless IMU Sensor (0.05° Static Accuracy, 250Hz Output, Bluetooth)](https://www.dfrobot.com/product-2857.html) | 69.00 | SPI, UART | 3D IMU-сенсор высокой точности (0.05°, 250 Гц, Bluetooth) |
| SEN0032 | [Fermion: ADXL345 Digital Triaxial Acceleration Sensor (Breakout) (±16g)](https://www.dfrobot.com/product-383.html) | 5.90 | — | 3-осевой акселерометр ±16g (Analog Devices ADXL345) |
| SEN0142 | [Fermion: MPU-6050 6 DOF Sensor (Breakout)](https://www.dfrobot.com/product-880.html) | 12.90 | — | 6-осевой IMU: акселерометр + гироскоп (InvenSense MPU-6050) |
| SEN0168 | [Fermion: BMA220 Digital Triaxial Acceleration Sensor (Breakout, ±16g)](https://www.dfrobot.com/product-1085.html) | 4.90 | — | трёхосевой акселерометр ±16g (Bosch BMA220) |
| SEN0183 | [Tilt Compensated Magnetic Compass (CMPS12)](https://www.dfrobot.com/product-1275.html) | 29.90 | — | магнитометр-компас с наклоном-компенсацией (Devantech CMPS12) |
| SEN0224 | [Gravity: I2C Triple Axis Accelerometer - LIS2DH (±16g)](https://www.dfrobot.com/product-1573.html) | 4.90 | — | 3-осевой акселерометр до ±16g (ST LIS2DH) |
| SEN0250 | [Gravity: I2C BMI160 6-Axis Inertial Motion Sensor](https://www.dfrobot.com/product-1716.html) | 9.90 | — | 6-осевой IMU: акселерометр + гироскоп (Bosch BMI160) |
| SEN0374 | [Fermion: BNO055 Intelligent 9-axis Sensor (Breakout)](https://www.dfrobot.com/product-2142.html) | 17.90 | — | интеллектуальный 9-осевой IMU с AHRS-сплавлением (Bosch BNO055) |
| SEN0405 | [Fermion: LIS2DW12 Triple Axis Accelerometer (Breakout) (±16g)](https://www.dfrobot.com/product-2337.html) | 3.90 | — | 3-осевой акселерометр ±2…±16g (ST LIS2DW12) |
| SEN0407 | [Fermion: I2C LIS331HH Triple Axis Accelerometer (Breakout) (±6g/±12g/±24g)](https://www.dfrobot.com/product-2312.html) | 15.50 | — | 3-осевой акселерометр ±6/±12/±24g (ST LIS331HH) |
| SEN0408 | [Fermion: I2C H3LIS200DL Triple Axis Accelerometer (Breakout) (±100g/±200g)](https://www.dfrobot.com/product-2314.html) | 14.90 | — | высокоперегрузочный 3-осевой акселерометр ±100/±200g (ST H3LIS200DL) |
| SEN0409 | [Gravity: I2C LIS2DW12 Triple Axis Accelerometer Sensor (±2g/±4g/±8g/±16g)](https://www.dfrobot.com/product-2348.html) | 3.90 | — | 3-осевой акселерометр ±2…±16g (ST LIS2DW12) |
| SEN0411 | [Gravity: I2C LIS331HH Triple Axis Accelerometer (±6g/±12g/±24g)](https://www.dfrobot.com/product-2288.html) | 15.50 | — | 3-осевой акселерометр ±6/±12/±24g (ST LIS331HH) |
| SEN0412 | [Gravity: I2C H3LIS200DL Triple Axis Accelerometer (±100g/±200g)](https://www.dfrobot.com/product-2315.html) | 13.90 | — | высокоперегрузочный 3-осевой акселерометр ±100/±200g (ST H3LIS200DL) |
| SEN0419 | [Fermion: BMM150 Triple Axis Magnetometer Sensor (Breakout)](https://www.dfrobot.com/product-2507.html) | 6.90 | SPI | 3-осевой магнитометр (Bosch BMM150) |
| SEN0443 | [Fermion: ICG 20660L 6-Axis IMU Sensor (Breakout, I2C/SPI) (Discontinued) †](https://www.dfrobot.com/product-2433.html) | 0.00 | SPI | 6-осевой IMU: акселерометр + гироскоп (TDK ICG-20660L) |
| SEN0529 | [Gravity: BMM150 Triple Axis Magnetometer Sensor](https://www.dfrobot.com/product-2626.html) | 8.90 | — | 3-осевой магнитометр (Bosch BMM150) |

## Биометрия и медицина (3)

| SKU | Модель / название | Цена, USD | Доп. интерфейсы | Описание (RU) |
|---|---|---|---|---|
| SEN0344 | [Fermion: MAX30102 PPG Heart Rate and Oximeter Sensor V2.0 (Breakout, I2C / UART)](https://www.dfrobot.com/product-2164.html) | 21.90 | — | пульсоксиметр + пульсомер (Maxim MAX30102) |
| SEN0359 | [Gravity: Capacitive Fingerprint Sensor (I2C, 80 Fingerprints)](https://www.dfrobot.com/product-2165.html) | 24.90 | — | ёмкостный сканер отпечатков пальцев (80 отпечатков) |
| SEN0518 | [Gravity: MAX30102 PPG Heart Rate and Oximeter Sensor (I2C/UART)](https://www.dfrobot.com/product-2529.html) | 21.90 | UART | пульсоксиметр + пульсомер (Maxim MAX30102) |

## Зрение и сканеры (5)

| SKU | Модель / название | Цена, USD | Доп. интерфейсы | Описание (RU) |
|---|---|---|---|---|
| SEN0187 | [RGB Color and Gesture Sensor for Arduino (I2C, 4 Gestures, 0~10cm) (Discontinued) †](https://www.dfrobot.com/product-1361.html) | 0.00 | — | сенсор распознавания жестов RGB-цветов |
| SEN0202 | [3D Gesture Sensor Module (I2C, 6 Gestures, 0-10cm)](https://www.dfrobot.com/product-1538.html) | 25.90 | — | 3D-сенсор распознавания жестов (4–6 жестов, 0–10 см) |
| SEN0315 | [Gravity: PAJ7620U2 3D Gesture Recognition Sensor (I2C, 13 Gestures, 3-20cm)](https://www.dfrobot.com/product-2003.html) | 13.90 | — | 3D-сенсор распознавания жестов, 13 жестов, 3–20 см |
| SEN0486 | [Gravity: Ring 2D QR Code Scanner](https://www.dfrobot.com/product-2485.html) | 39.90 | — | сканер 2D QR-кодов |
| SEN0543 | [Fermion: GR10-30 Gesture Sensor (Breakout, UART & I2C, 12 Gestures, 0~30cm)](https://www.dfrobot.com/product-2654.html) | 19.90 | UART | сенсор жестов, 12 жестов, 0–30 см (UART/I2C) |

## Электрика и питание (2)

| SKU | Модель / название | Цена, USD | Доп. интерфейсы | Описание (RU) |
|---|---|---|---|---|
| DFR0563 | [Gravity: I2C 3.7V Li Battery Fuel Gauge](https://www.dfrobot.com/product-1734.html) | 9.90 | — | монитор аккумулятора Li-ion: заряд, ток, напряжение |
| SEN0291 | [Gravity: I2C Digital Wattmeter](https://www.dfrobot.com/product-1827.html) | 6.90 | — | цифровой измеритель мощности/тока |

## Расширение ввода-вывода (2)

| SKU | Модель / название | Цена, USD | Доп. интерфейсы | Описание (RU) |
|---|---|---|---|---|
| DFR0626 | [Gravity: MCP23017 I2C 16 Digital IO Expansion Module](https://www.dfrobot.com/product-2002.html) | 5.90 | — | расширитель ввода-вывода I2C → 16 цифровых линий (Microchip MCP23017) |
| DFR0979 | [Gravity: CH423 I2C 24 Digital IO Expansion Module](https://www.dfrobot.com/product-2627.html) | 4.90 | Digital | расширитель ввода-вывода I2C → 24 цифровых линии (WCH CH423) |

## ЦАП (DAC) (6)

| SKU | Модель / название | Цена, USD | Доп. интерфейсы | Описание (RU) |
|---|---|---|---|---|
| DFR0552 | [Gravity: I2C 12-Bit DAC Module](https://www.dfrobot.com/product-1721.html) | 4.90 | — | 12-битный I2C DAC |
| DFR0971 | [Gravity: 2-Channel I2C DAC Module (0-10V)](https://www.dfrobot.com/product-2613.html) | 9.90 | — | 2-канальный I2C DAC с выходом 0-10 В |
| DFR1034 | [Gravity: GP8503 2-Channel 12-bit I2C DAC Module (0-2.5V / 0-VCC)](https://www.dfrobot.com/product-2754.html) | 9.90 | — | 2-канальный 12-битный I2C DAC 0–2.5 В / 0–VCC |
| DFR1035 | [Gravity: GP8512 1-Channel 15-Bit I2C DAC Module (0-2.5V/VCC)](https://www.dfrobot.com/product-2753.html) | 9.90 | — | 1-канальный 15-битный I2C DAC 0–2.5 В / 0–VCC |
| DFR1071 | [Gravity: GP8211 I2C 15-bit DAC Module (0-5V/10V)](https://www.dfrobot.com/product-2757.html) | 9.90 | — | 15-битный I2C DAC 0–5 В / 0–10 В |
| DFR1073 | [Gravity: GP8413 2-Channel 15-bit I2C to 0-5V/10V DAC Module](https://www.dfrobot.com/product-2756.html) | 14.90 | — | 2-канальный 15-битный I2C DAC 0–5 В / 0–10 В |

## Дисплеи (6)

| SKU | Модель / название | Цена, USD | Доп. интерфейсы | Описание (RU) |
|---|---|---|---|---|
| DFR0154 | [I2C 20x4 Character LCD Display Module for Arduino (Blue Backlight)](https://www.dfrobot.com/product-590.html) | 14.00 | — | символьный LCD 20×4 с I2C-адаптером |
| DFR0374 | [I2C RGB Backlight LCD 16x2 Display Module for Arduino (Black Text)](https://www.dfrobot.com/product-1363.html) | 12.90 | Analog, Digital, UART | символьный LCD 16×2 с I2C-адаптером и RGB-подсветкой |
| DFR0647 | [Fermion: SSD1306 Monochrome 0.91" 128x32 OLED Display (Breakout, I2C)](https://www.dfrobot.com/product-2019.html) | 9.90 | — | монохромный OLED 0.91" 128×32 (SSD1306), I2C |
| DFR0648 | [Fermion: Monochrome 0.91” 128x32 I2C OLED Display (Breakout)](https://www.dfrobot.com/product-2018.html) | 9.90 | — | монохромный OLED 0.91" 128×32 (SSD1306), I2C |
| DFR0650 | [Fermion: Monochrome 0.96" 128x64 I2C/SPI OLED Display (Breakout)](https://www.dfrobot.com/product-2017.html) | 14.50 | — | монохромный OLED 0.96" 128×64 (SSD1306), I2C/SPI |
| DFR0936 | [I2C RGB Backlight LCD 16x2 Display Module for Arduino (RGB Text)](https://www.dfrobot.com/product-2612.html) | 12.90 | — | символьный LCD 16×2 с I2C-адаптером и RGB-подсветкой |

## Часы реального времени (RTC) (4)

| SKU | Модель / название | Цена, USD | Доп. интерфейсы | Описание (RU) |
|---|---|---|---|---|
| DFR0641 | [Fermion: DS3231M MEMS Precise RTC (Breakout, I2C)](https://www.dfrobot.com/product-1991.html) | 6.90 | — | часы реального времени (RTC) DS3231M (MEMS-резонатор) |
| DFR0819 | [Fermion: DS3231 Precise RTC (Breakout)](https://www.dfrobot.com/product-2313.html) | 10.90 | — | высокоточные часы реального времени (RTC) DS3231 |
| DFR0821 | [Fermion: DS3232 Precise RTC (Breakout)](https://www.dfrobot.com/product-2304.html) | 12.00 | — | высокоточные часы реального времени (RTC) DS3232 + SRAM |

## Кнопки, энкодеры (2)

| SKU | Модель / название | Цена, USD | Доп. интерфейсы | Описание (RU) |
|---|---|---|---|---|
| DFR0991 | [Gravity: I2C RGB LED Colorful Button Module](https://www.dfrobot.com/product-2634.html) | 9.90 | — | RGB-кнопка с подсветкой, управление по I2C |
| SEN0502 | [Gravity: 360 Degree Rotary Encoder Module (I2C)](https://www.dfrobot.com/product-2575.html) | 9.90 | — | энкодер 360° с интерфейсом I2C |

## Звук и речь (1)

| SKU | Модель / название | Цена, USD | Доп. интерфейсы | Описание (RU) |
|---|---|---|---|---|
| DFR0699 | [Gravity: I2C Voice Recorder Module EDU](https://www.dfrobot.com/product-2359.html) | 9.90 | — | модуль записи голоса |

## Навигация GNSS (2)

| SKU | Модель / название | Цена, USD | Доп. интерфейсы | Описание (RU) |
|---|---|---|---|---|
| DFR1103 | [Gravity: GNSS GPS BeiDou Positioning Module with RTC - I2C&UART](https://www.dfrobot.com/product-2815.html) | 25.90 | UART | GNSS-приёмник GPS/BeiDou с RTC (I2C/UART) |
| TEL0157 | [Gravity: GNSS GPS BeiDou Receiver Module - I2C&UART](https://www.dfrobot.com/product-2651.html) | 17.90 | UART | GNSS-приёмник GPS/BeiDou с RTC (I2C/UART) |

## Связь и интерфейсные мосты (3)

| SKU | Модель / название | Цена, USD | Доп. интерфейсы | Описание (RU) |
|---|---|---|---|---|
| DFR0627 | [Gravity: I2C to Dual UART Module](https://www.dfrobot.com/product-2001.html) | 8.00 | — | расширение I2C → 2 порта UART |
| TEL0126 | [Gravity: WiFi IoT Module (I2C/UART, 2.4GHz)](https://www.dfrobot.com/product-2180.html) | 13.90 | UART | Wi-Fi модуль 2.4 ГГц (мост I2C/UART) |
| TEL0168 | [Fermion: BLE Sensor Beacon Pack (5PCS)](https://www.dfrobot.com/product-2765.html) | 16.90 | Analog, Digital | набор BLE-маячков-сенсоров (5 шт) |

## Природные явления (1)

| SKU | Модель / название | Цена, USD | Доп. интерфейсы | Описание (RU) |
|---|---|---|---|---|
| SEN0290 | [Gravity: 40km AS3935 Lightning Distance Sensor (I2C)](https://www.dfrobot.com/product-1828.html) | 21.90 | — | детектор молний, дистанция до 40 км (AMS AS3935) |

